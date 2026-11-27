"""
Corre la odometria sobre una sesion ya grabada con varios juegos de parametros
y compara las trayectorias. NO escribe nada en la carpeta de la sesion.

Uso (desde la raiz del repo):
  python analisis/comparar_sesion.py . captured_frames/session_XXXX
"""
import json, sys, time
from pathlib import Path
import cv2, numpy as np

REPO = Path(sys.argv[1]).resolve()
SD = Path(sys.argv[2]).resolve()
sys.path.insert(0, str(REPO))
from rectificacion import load_rectification
import visual_odometry as vo_mod
from visual_odometry import VisualOdometry

# Mismos juegos de parametros que en el repo (ver PERFILES en visual_odometry.py)
INICIALES = dict(vo_mod.PERFIL_INICIALES)
AG = dict(vo_mod.PERFIL_AG)                                     # perfil "ag" = mejor AG (semilla 4)
AG_24NOV = dict(vo_mod.PERFIL_AG_24NOV)                         # AG unificado del 24-nov
AG_VIEJO = dict(orb_nfeatures=1157, orb_scaleFactor=1.457, orb_nlevels=5, orb_patchSize=32,
                orb_edgeThreshold=32, orb_fastThreshold=18, lowe_ratio=0.6149, disp_min=9.9935,
                pnp_iterations=382, pnp_reproj_err=2.8054, min_pnp_matches=33, min_pnp_inliers=33,
                floor_band=0.3191)   # commit ff52825 (AG sobre la copia vieja)


JUEGOS = [("iniciales (config. de Chris)", INICIALES), ("AG en GitHub (ff52825)", AG_VIEJO),
          ("AG unificado 24-nov", AG_24NOV), ("AG semilla 4 (perfil ag)", AG)]


def rangos(idx):
    """[3,4,5,9] -> '3-5, 9'"""
    if not idx:
        return "ninguno"
    out, a, b = [], idx[0], idx[0]
    for i in idx[1:]:
        if i == b + 1:
            b = i
        else:
            out.append(f"{a}-{b}" if b > a else f"{a}"); a = b = i
    out.append(f"{a}-{b}" if b > a else f"{a}")
    return ", ".join(out)


info = json.load(open(SD / 'session_info.json'))
lw, lh = info['lente_izquierdo_recibido']
_, _, Q, K = load_rectification(SD / 'estereo_cal.json', lw, lh)
frames = []
for dp in sorted((SD / 'disparity_raw').glob('disp_*.npy')):
    idx = int(dp.stem.replace('disp_', ''))
    img = cv2.imread(str(SD / 'left_rect' / f'left_{idx:06d}.jpg'))
    if img is not None:
        frames.append((idx, img, np.load(str(dp))))
print(f"\nSesion {SD.name}: {len(frames)} frames ({lw}x{lh} por lente)\n")

for nombre, prm in JUEGOS:
    vo = VisualOdometry(Q, K, inclinacion_deg=info.get('inclinacion_camara_deg'),
                        params=dict(prm, store_frame_points=False), verbose=False)
    t0 = time.perf_counter(); fallidos = []
    for k, (idx, img, disp) in enumerate(frames):
        r = vo.update(img, disp, frame_idx=idx)
        if r is None and k > 0:
            fallidos.append(idx)
    dt = time.perf_counter() - t0
    poses = vo.get_all_poses(); ids = sorted(poses)
    c = np.array([poses[i][:3, 3] for i in ids]) / 1000.0           # metros
    A = vo.A if vo.A is not None else np.eye(3)
    cp = c @ A.T                                                     # al sistema del piso
    rec = np.linalg.norm(np.diff(cp[:, [0, 2]], axis=0), axis=1).sum()
    dist = np.linalg.norm(cp[:, [0, 2]] - cp[0, [0, 2]], axis=1)
    yaw = []
    for i in ids:
        R = A @ poses[i][:3, :3] @ A.T
        yaw.append(np.arctan2(R[0, 2] - R[2, 0], R[0, 0] + R[2, 2]))
    yaw = np.degrees(np.unwrap(yaw))
    ok = len(frames) - 1 - len(fallidos)
    print(f"== {nombre}")
    print(f"   pose valida:      {ok}/{len(frames)-1} ({100*ok/(len(frames)-1):.1f} %)   [{1000*dt/len(frames):.0f} ms/frame]")
    print(f"   frames fallidos:  {rangos(fallidos)}")
    print(f"   recorrido total:  {rec:.2f} m")
    print(f"   punto mas lejano: {dist.max():.2f} m de la salida (frame {ids[int(dist.argmax())]})")
    print(f"   giro neto:        {yaw[-1]-yaw[0]:+.0f} grados   (max {yaw.max()-yaw[0]:+.0f}, min {yaw.min()-yaw[0]:+.0f})")
    print(f"   final:            a {dist[-1]:.2f} m de la salida")
    piso = vo.floor_info['origen'] if vo.floor_info else 'NO detectado (6D)'
    print(f"   piso:             {piso}\n")
