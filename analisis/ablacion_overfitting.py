"""
ablacion_overfitting.py - Que parametro del AG del 24-nov causa los fallos en KITTI 06.

Toma el mejor individuo del AG del 24-nov y cambia UN parametro a la vez al valor de la
configuracion de Chris; mide ATE, cobertura y frames fallidos en KITTI 07 y 06.
Uso (desde la raiz del repo):  python analisis/ablacion_overfitting.py
Escribe analisis/ablacion_overfitting.md
"""
import contextlib, io, json, sys
import multiprocessing as mp
from pathlib import Path
import cv2

AQUI = Path(__file__).resolve().parent
GA = AQUI.parent / "GA"
sys.path.insert(0, str(GA)); sys.path.insert(0, str(AQUI.parent))
import VO                      # noqa: E402
import visual_odometry as vom  # noqa: E402

AG = json.load(open(GA / "resultados_20261124_213232" / "best_vo_params.json"))["best_params"]
CHRIS = vom.PERFIL_INICIALES
VARIANTES = [("AG 24-nov (sin cambios)", {}),
             ("AG con disp_min de Chris (2.0)", {"disp_min": 2.0}),
             ("AG con lowe_ratio de Chris (0.75)", {"lowe_ratio": 0.75}),
             ("AG con min_pnp_inliers de Chris (12)", {"min_pnp_inliers": 12, "min_pnp_matches": 12}),
             ("AG con orb_fastThreshold de Chris (10)", {"orb_fastThreshold": 10}),
             ("Config. de Chris", "chris")]
CACHE = {}


def init():
    cv2.setNumThreads(1)
    from evaluator import KITTIDatasetCache
    with contextlib.redirect_stdout(io.StringIO()):
        for s in ("07", "06"):
            CACHE[s] = KITTIDatasetCache(GA / s, GA / ("disparidad" if s == "07" else f"disparidad_{s}"), GA / f"{s}.txt", 0, 1101)


def params(cambio):
    p = dict(VO.DEFAULT_VO_PARAMS)
    if cambio == "chris":
        p.update(CHRIS); p["floor_ransac_mm"] = 40.0
    else:
        p.update({k: AG[k] for k in AG if k in p}); p.update(cambio)
    return p


def job(arg):
    nombre, cambio, s = arg
    import evaluator
    f, i = evaluator.evaluate_vo_params(params(cambio), CACHE[s])
    return nombre, s, i


if __name__ == "__main__":
    init()
    with mp.get_context("fork").Pool(12) as pool:
        res = pool.map(job, [(n, c, s) for n, c in VARIANTES for s in ("07", "06")])
    R = {(n, s): i for n, s, i in res}
    L = ["# Ablación: qué parámetro del AG del 24-nov causa los fallos en KITTI 06", "",
         "Se cambia un parámetro a la vez del mejor individuo del AG del 24-nov al valor de la configuración de Chris.", "",
         "| Variante | ATE 07 (m) | ATE 06 (m) | Cobertura 06 | Frames sin pose en 06 |", "|---|---|---|---|---|"]
    for n, _ in VARIANTES:
        a, b = R[(n, "07")], R[(n, "06")]
        L.append(f"| {n} | {a['ate_rmse']:.3f} | {b['ate_rmse']:.3f} | {100*b['coverage']:.1f} % | {round((1-b['coverage'])*1101)} |")
    (AQUI / "ablacion_overfitting.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
