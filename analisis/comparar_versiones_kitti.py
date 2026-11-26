"""
comparar_versiones_kitti.py - Compara en KITTI 07 la odometria de tres versiones del repo:

  b049107  antes del AG (parametros originales del carrito)
  ff52825  AG en GitHub (tandas del 15-nov sobre la copia vieja GA/VO.py)
  7ece09a  AG unificado (corrida de 60 min sobre visual_odometry.py)

Cada version usa SU PROPIO visual_odometry.py (extraido con git show en versiones/<commit>/).
Solo se cambian, igual para las tres, las constantes que dependen de la escala de la
escena (KITTI: auto con 537 mm de base que avanza hasta 2.5 m por frame), con los mismos
valores que usa el AG (GA/VO.py). Las metricas salen de GA/evaluator.py (evo).

Uso (desde la raiz del repo):  python analisis/comparar_versiones_kitti.py [--seq 06]
(necesita los datos de KITTI en GA/, ver GA/README.md, y evo instalado)
Escribe analisis/resultados_versiones_kitti.md, .json y fig_versiones_kitti.png
"""
import contextlib, importlib.util, io, json, subprocess, sys, time
import multiprocessing as mp
from pathlib import Path
import numpy as np

AQUI = Path(__file__).resolve().parent
REPO = AQUI.parent
GA = REPO / "GA"
sys.path.insert(0, str(GA))

VERSIONES = [
    ("b049107", "Antes del AG"),
    ("ff52825", "AG en GitHub (copia vieja)"),
    ("7ece09a", "AG unificado (local)"),
]
# Escala de la escena KITTI (mismos valores que GA/VO.py); se aplican igual a las tres versiones
ESCENA_KITTI = dict(JUMP_MAX_TRANS=2500.0, JUMP_MAX_ROT=20.0, FLOOR_Z_MAX=15000.0,
                    FLOOR_RANSAC_MM=40.0, PNP_Z_MAX=float("inf"),
                    USE_ICP=False, USE_LOOP_CLOSURE=False, USE_PLANAR=True, MAX_FALLOS=5)
CACHE = None
# Secuencia a evaluar (--seq): 07 = la que uso el AG para entrenar; 06 = validacion (nunca vista)
SEQ = "07"
for _i, _a in enumerate(sys.argv):
    if _a == "--seq" and _i + 1 < len(sys.argv):
        SEQ = sys.argv[_i + 1]
DISP_DIR = GA / ("disparidad" if SEQ == "07" else f"disparidad_{SEQ}")
SUFIJO = "" if SEQ == "07" else SEQ
N_FRAMES = sum(1 for l in open(GA / f"{SEQ}.txt") if l.strip())   # 1101 en 06 y 07, 1591 en 09


def extraer_versiones():
    """Copia visual_odometry.py de cada commit a analisis/versiones/<commit>/ (git show)."""
    for commit, _ in VERSIONES:
        destino = AQUI / "versiones" / commit / "visual_odometry.py"
        if not destino.exists():
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(subprocess.check_output(
                ["git", "-C", str(REPO), "show", f"{commit}:visual_odometry.py"], text=True), encoding="utf-8")


def cargar_modulo(commit):
    spec = importlib.util.spec_from_file_location(f"vo_{commit}", AQUI / "versiones" / commit / "visual_odometry.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for k, v in ESCENA_KITTI.items():
        setattr(mod, k, v)
    return mod


def init():
    global CACHE
    import cv2
    cv2.setNumThreads(1)
    from evaluator import KITTIDatasetCache
    with contextlib.redirect_stdout(io.StringIO()):
        CACHE = KITTIDatasetCache(GA / SEQ, DISP_DIR, GA / f"{SEQ}.txt", 0, N_FRAMES)


def evaluar(commit):
    import evaluator
    from evo.core.trajectory import PoseTrajectory3D
    from evo.core import sync
    mod = cargar_modulo(commit)
    poses_guardadas = {}

    def fabrica(Q, K, params=None, verbose=False):        # las versiones viejas no aceptan params
        vo = mod.VisualOdometry(Q, K)
        poses_guardadas["vo"] = vo
        return vo

    evaluator.VisualOdometry = fabrica
    t0 = time.perf_counter()
    with contextlib.redirect_stdout(io.StringIO()):
        fit, info = evaluator.evaluate_vo_params({}, CACHE)
    dt = time.perf_counter() - t0
    # trayectoria alineada para la figura
    P = poses_guardadas["vo"].get_all_poses(); ts = sorted(P)
    est = [P[t].copy() for t in ts]
    for T in est:
        T[:3, 3] /= 1000.0
    te = PoseTrajectory3D(poses_se3=est, timestamps=np.array(ts, float))
    tg = PoseTrajectory3D(poses_se3=CACHE.gt_poses, timestamps=np.array(CACHE.frame_ids, float))
    tg, te = sync.associate_trajectories(tg, te, max_diff=0.1)
    te.align(tg, correct_scale=False)
    return commit, fit, info, dt, tg.positions_xyz, te.positions_xyz


if __name__ == "__main__":
    extraer_versiones()
    with mp.get_context("fork").Pool(3, initializer=init) as pool:
        res = pool.map(evaluar, [c for c, _ in VERSIONES])
    nombres = dict(VERSIONES)
    recorrido = None
    filas = []
    for commit, fit, info, dt, gt, est in res:
        if recorrido is None:
            recorrido = float(np.linalg.norm(np.diff(gt, axis=0), axis=1).sum())
        filas.append(dict(commit=commit, version=nombres[commit], fitness=fit, ate=info.get("ate_rmse"),
                          rpe_t=info.get("rpe_trans_rmse"), rpe_r=info.get("rpe_rot_rmse"),
                          cobertura=info.get("coverage"), segundos=dt))
        print(f"{commit} {nombres[commit]:28s} F={fit:8.3f} ATE={info.get('ate_rmse')} "
              f"RPEt={info.get('rpe_trans_rmse')} RPEr={info.get('rpe_rot_rmse')} cov={info.get('coverage'):.3f} ({dt:.0f}s)")
    json.dump({"escena_kitti": {k: (str(v) if v == float('inf') else v) for k, v in ESCENA_KITTI.items()},
               "recorrido_m": recorrido, "resultados": filas},
              open(AQUI / f"resultados_versiones_kitti{SUFIJO}.json", "w"), indent=2)

    base = filas[0]["ate"]
    titulo = {"07": "07 (secuencia de entrenamiento del AG)", "06": "06 (validación: el AG de la 07 nunca la vio)",
              "09": "09 (prueba final: ningún AG la usa para entrenar)"}.get(SEQ, SEQ)
    L = [f"# Comparación de versiones en KITTI {titulo}", "",
         f"Secuencia KITTI {SEQ}: {N_FRAMES} frames, {recorrido:.1f} m. Cada versión usa su propio `visual_odometry.py`; "
         "solo se fijan igual para todas las constantes de escala de la escena (ver `comparar_versiones_kitti.py`).", "",
         "| Versión | Commit | Fitness | ATE (m) | ATE / recorrido | RPE trasl. (m) | RPE rot. (°) | Cobertura | ATE vs. antes del AG |",
         "|---|---|---|---|---|---|---|---|---|"]
    for f in filas:
        cambio = "—" if f is filas[0] else f"{100*(f['ate']-base)/base:+.1f} %"
        L.append(f"| {f['version']} | `{f['commit']}` | {f['fitness']:.3f} | {f['ate']:.3f} | {100*f['ate']/recorrido:.2f} % | "
                 f"{f['rpe_t']:.4f} | {f['rpe_r']:.4f} | {f['cobertura']:.3f} | {cambio} |")
    (AQUI / f"resultados_versiones_kitti{SUFIJO}.md").write_text("\n".join(L) + "\n", encoding="utf-8")

    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "serif", "font.size": 8, "savefig.dpi": 300})
    fig, ax = plt.subplots(figsize=(3.45, 3.0))
    colores = ["#d9822b", "#7a7a7a", "#1f5fa8"]
    ax.plot(res[0][4][:, 0], res[0][4][:, 2], color="k", lw=1.6, label="Ground truth")
    for (commit, fit, info, dt, gt, est), c in zip(res, colores):
        ax.plot(est[:, 0], est[:, 2], color=c, lw=1, label=f"{nombres[commit]} ({info['ate_rmse']:.2f} m)")
    ax.set_aspect("equal"); ax.set_xlabel("x (m)"); ax.set_ylabel("z (m)"); ax.grid(alpha=0.25)
    if SEQ == "07":
        ax.legend(frameon=False, fontsize=6.5, loc="center", bbox_to_anchor=(0.6, 0.27))
    else:   # en otras rutas la leyenda va debajo para no tapar la trayectoria
        ax.legend(frameon=False, fontsize=6.5, loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=2)
    fig.savefig(AQUI / f"fig_versiones_kitti{SUFIJO}.png", bbox_inches="tight", pad_inches=0.03)
    print("ok", AQUI / f"resultados_versiones_kitti{SUFIJO}.md")
