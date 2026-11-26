"""
preparar_kitti_raw.py - Convierte un recorrido "raw" de KITTI al formato de odometria que usa el AG.

KITTI no ofrece las secuencias de odometria por separado (el paquete de color pesa 65 GB),
pero cada secuencia es un tramo de un recorrido raw, cuyas imagenes vienen ya rectificadas:

    secuencia  recorrido raw                 frames
    06         2011_09_30_drive_0020_sync    0 - 1100
    07         2011_09_30_drive_0027_sync    0 - 1100

El script deja, igual que GA/07:
    <salida>/<seq>/image_2/000000.png ...   camara izquierda a color (image_02)
    <salida>/<seq>/image_3/000000.png ...   camara derecha a color (image_03)
    <salida>/<seq>/calib.txt                P0..P3 (de P_rect_00..03 de calib_cam_to_cam.txt)
    <salida>/<seq>.txt                      trayectoria real (poses/<seq>.txt de data_odometry_poses.zip)

Uso:
  python preparar_kitti_raw.py --seq 06 --frames 1101 \
      --raw 2011_09_30_drive_0020_sync.zip --calib 2011_09_30_calib.zip \
      --poses data_odometry_poses.zip --salida "Datos evolutivo/kitti_06"
"""
import argparse
import zipfile
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seq", required=True)
    ap.add_argument("--frames", type=int, required=True)
    ap.add_argument("--raw", required=True)
    ap.add_argument("--calib", required=True)
    ap.add_argument("--poses", required=True)
    ap.add_argument("--salida", required=True)
    a = ap.parse_args()

    out = Path(a.salida)
    seq_dir = out / a.seq
    for cam_raw, cam_odo in (("image_02", "image_2"), ("image_03", "image_3")):
        (seq_dir / cam_odo).mkdir(parents=True, exist_ok=True)

    # 1) Imagenes: frames 0..N-1 de image_02 e image_03, renombradas a 6 digitos
    with zipfile.ZipFile(a.raw) as zf:
        nombres = set(zf.namelist())
        raiz = next(n.split("image_02")[0] for n in nombres if "/image_02/data/" in n)
        for i in range(a.frames):
            for cam_raw, cam_odo in (("image_02", "image_2"), ("image_03", "image_3")):
                origen = f"{raiz}{cam_raw}/data/{i:010d}.png"
                if origen not in nombres:
                    raise SystemExit(f"Falta {origen} en {a.raw}")
                (seq_dir / cam_odo / f"{i:06d}.png").write_bytes(zf.read(origen))

    # 2) Calibracion: P_rect_0X de calib_cam_to_cam.txt -> P0..P3 como en calib.txt de odometria
    with zipfile.ZipFile(a.calib) as zf:
        txt = zf.read(next(n for n in zf.namelist() if n.endswith("calib_cam_to_cam.txt"))).decode()
    rect = {}
    for linea in txt.splitlines():
        clave, _, valores = linea.partition(":")
        if clave.startswith("P_rect_0"):
            rect[int(clave[-1])] = valores.strip()
    (seq_dir / "calib.txt").write_text("".join(f"P{k}: {rect[k]}\n" for k in range(4)))

    # 3) Trayectoria real
    with zipfile.ZipFile(a.poses) as zf:
        poses = zf.read(f"dataset/poses/{a.seq}.txt").decode()
    n_poses = sum(1 for l in poses.splitlines() if l.strip())
    (out / f"{a.seq}.txt").write_text(poses)
    if n_poses != a.frames:
        print(f"AVISO: {n_poses} poses en {a.seq}.txt y {a.frames} frames extraidos")
    print(f"Listo: {a.frames} pares en {seq_dir}, {n_poses} poses en {out / (a.seq + '.txt')}")


if __name__ == "__main__":
    main()
