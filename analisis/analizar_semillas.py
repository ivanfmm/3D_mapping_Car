"""
analizar_semillas.py - Analiza las corridas del AG de la noche del 25-nov-2026.

1. Variabilidad del mejor cromosoma entre 4 semillas independientes (aptitud estandar):
   posicion normalizada de cada gen en su rango, media, desviacion y rango entre semillas.
2. Evalua, con las mismas metricas, cada mejor individuo (4 semillas, aptitud curvas y la
   corrida unificada del 24-nov) y la configuracion de Chris en:
     - KITTI 07 (entrenamiento) y KITTI 06 (validacion, nunca vista): ATE, RPE, cobertura
     - las dos sesiones del carrito: cobertura, giro neto y distancias
3. Elige el mejor por generalizacion (ATE en KITTI 06) y lo compara contra la config. de Chris
   en el carrito.

Uso (desde la raiz del repo):  python analisis/analizar_semillas.py
Escribe analisis/resultados_semillas.md, .json, fig_semillas_genes.png y fig_semillas_convergencia.png
"""
import contextlib, csv, io, json, sys
import multiprocessing as mp
from pathlib import Path
import numpy as np

AQUI = Path(__file__).resolve().parent
REPO = AQUI.parent
GA = REPO / "GA"
sys.path.insert(0, str(GA)); sys.path.insert(0, str(REPO))

import VO                                            # noqa: E402  (linea base KITTI)
import visual_odometry as vom                        # noqa: E402
from correr_ga_presupuesto import GENE_SPECS_AMPLIO  # noqa: E402

SESIONES = ["session_20261125_201349", "session_20261125_203532"]
NOMBRE_SESION = {"session_20261125_201349": "ida y vuelta", "session_20261125_203532": "recta"}
DATOS = {}


def corridas():
    out = []
    for s in (1, 2, 3, 4):
        d = sorted(GA.glob(f"resultados_*_semilla{s}"))
        if d:
            out.append((f"semilla {s}", d[-1]))
    d = sorted(GA.glob("resultados_*_curvas"))
    if d:
        out.append(("aptitud curvas", d[-1]))
    d = sorted(GA.glob("resultados_*_multi0706"))
    if d:
        out.append(("entrenado 07+06", d[-1]))
    out.append(("unificado 24-nov", GA / "resultados_20261124_213232"))
    return out


def genes_de(params):
    return {n: params[n] for n, *_ in GENE_SPECS_AMPLIO}


def params_kitti(genes):
    p = dict(VO.DEFAULT_VO_PARAMS); p.update(genes)
    p["orb_edgeThreshold"] = p["orb_patchSize"]; p["min_pnp_matches"] = p["min_pnp_inliers"]
    return p


def params_carrito(genes):
    p = vom._params_constantes()
    p.update({k: v for k, v in genes.items() if k != "floor_ransac_mm"})   # depende de la escala
    p["orb_edgeThreshold"] = p["orb_patchSize"]; p["min_pnp_matches"] = p["min_pnp_inliers"]
    p["store_frame_points"] = False
    return p


def cargar():
    import cv2
    cv2.setNumThreads(1)
    from evaluator import KITTIDatasetCache
    sys.path.insert(0, str(AQUI))
    with contextlib.redirect_stdout(io.StringIO()):
        DATOS["kitti07"] = KITTIDatasetCache(GA / "07", GA / "disparidad", GA / "07.txt", 0, 1101)
        DATOS["kitti06"] = KITTIDatasetCache(GA / "06", GA / "disparidad_06", GA / "06.txt", 0, 1101)
        if (GA / "09.txt").exists() and (GA / "disparidad_09").exists():
            n09 = sum(1 for l in open(GA / "09.txt") if l.strip())
            DATOS["kitti09"] = KITTIDatasetCache(GA / "09", GA / "disparidad_09", GA / "09.txt", 0, n09)
    from rectificacion import load_rectification
    for s in SESIONES:
        sd = REPO / "captured_frames" / s
        info = json.load(open(sd / "session_info.json"))
        lw, lh = info["lente_izquierdo_recibido"]
        with contextlib.redirect_stdout(io.StringIO()):
            _, _, Q, K = load_rectification(sd / "estereo_cal.json", lw, lh)
        frames = []
        for dp in sorted((sd / "disparity_raw").glob("disp_*.npy")):
            idx = int(dp.stem.replace("disp_", ""))
            g = cv2.imread(str(sd / "left_rect" / f"left_{idx:06d}.jpg"), cv2.IMREAD_GRAYSCALE)
            if g is not None:
                frames.append((idx, g, np.load(str(dp)).astype(np.float16)))
        DATOS[s] = (Q, K, info.get("inclinacion_camara_deg"), frames)


def trabajo(job):
    nombre, genes, dataset = job
    import cv2
    cv2.setNumThreads(1)
    if dataset.startswith("kitti"):
        import evaluator
        evaluator.APTITUD.clear(); evaluator.APTITUD.update(evaluator.APTITUDES["estandar"])
        f, info = evaluator.evaluate_vo_params(params_kitti(genes), DATOS[dataset])
        return nombre, dataset, {"fitness": f, "ate": info.get("ate_rmse"), "rpe_t": info.get("rpe_trans_rmse"),
                                 "rpe_r": info.get("rpe_rot_rmse"), "cobertura": info.get("coverage")}
    Q, K, incl, frames = DATOS[dataset]
    vo = vom.VisualOdometry(Q, K, inclinacion_deg=incl, params=params_carrito(genes), verbose=False)
    ok = 0
    for k, (idx, g, d) in enumerate(frames):
        ok += (vo.update(g, d, frame_idx=idx) is not None) and k > 0
    poses = vo.get_all_poses(); ids = sorted(poses)
    A = vo.A if vo.A is not None else np.eye(3)
    c = np.array([A @ poses[i][:3, 3] for i in ids]) / 1000.0
    rec = float(np.linalg.norm(np.diff(c[:, [0, 2]], axis=0), axis=1).sum())
    dist = np.linalg.norm(c[:, [0, 2]] - c[0, [0, 2]], axis=1)
    yaw = []
    for i in ids:
        R = A @ poses[i][:3, :3] @ A.T
        yaw.append(np.arctan2(R[0, 2] - R[2, 0], R[0, 0] + R[2, 2]))
    yaw = np.degrees(np.unwrap(yaw))
    return nombre, dataset, {"cobertura": ok / (len(frames) - 1), "recorrido_m": rec, "mas_lejos_m": float(dist.max()),
                             "final_m": float(dist[-1]), "giro_deg": float(yaw[-1] - yaw[0])}


def main():
    runs = corridas()
    info_runs = {}
    for nombre, d in runs:
        b = json.load(open(d / "best_vo_params.json"))
        hist = list(csv.DictReader(open(d / "ga_history.csv")))
        info_runs[nombre] = dict(carpeta=d.name, genes=genes_de(b["best_params"]), fitness_entrenamiento=b["best_fitness"],
                                 generaciones=len(hist) - 1, historia=[float(h["best_fitness"]) for h in hist])
    configs = [("config. de Chris", dict(vom.PERFIL_INICIALES, floor_ransac_mm=40.0))] + \
              [(n, info_runs[n]["genes"]) for n, _ in runs]
    cargar()
    datasets = [d for d in ("kitti07", "kitti06", "kitti09") if d in DATOS] + SESIONES
    with mp.get_context("fork").Pool(min(20, len(configs) * len(datasets))) as pool:
        res = pool.map(trabajo, [(n, g, ds) for n, g in configs for ds in datasets])
    R = {}
    for n, ds, m in res:
        R.setdefault(n, {})[ds] = m

    # --- variabilidad entre semillas
    semillas = [n for n, _ in runs if n.startswith("semilla")]
    var = []
    for gname, lo, hi, _ in GENE_SPECS_AMPLIO:
        vals = np.array([info_runs[s]["genes"][gname] for s in semillas], dtype=float)
        norm = (vals - lo) / (hi - lo)
        var.append(dict(gen=gname, valores=vals.tolist(), media=float(vals.mean()), desv=float(vals.std(ddof=1)) if len(vals) > 1 else 0.0,
                        rango_norm=float(norm.max() - norm.min()) if len(vals) else 0.0, lo=lo, hi=hi))

    # --- ganador por generalizacion entre las corridas del AG:
    # KITTI 09 si existe (ninguna corrida la uso para entrenar); si no, KITTI 06.
    prueba = "kitti09" if "kitti09" in datasets else "kitti06"
    candidatos = [n for n, _ in runs]
    ganador = min(candidatos, key=lambda n: R[n][prueba]["ate"] or 1e9)

    json.dump({"corridas": info_runs, "resultados": R, "variabilidad": var, "ganador": ganador},
              open(AQUI / "resultados_semillas.json", "w"), indent=2, default=float)

    # --- tablas
    f3 = lambda x, n=3: "–" if x is None else f"{x:.{n}f}"
    L = ["# Corridas del AG del 25-nov-2026: semillas y aptitud con curvas", "",
         "Generado por `analisis/analizar_semillas.py`. Todas las métricas se calcularon de nuevo aquí, con el mismo código y los mismos datos.", "",
         "## 1. Corridas", "", "| Corrida | Carpeta | Generaciones | Fitness de entrenamiento |", "|---|---|---|---|"]
    for n, _ in runs:
        i = info_runs[n]
        L.append(f"| {n} | `GA/{i['carpeta']}/` | {i['generaciones']} | {i['fitness_entrenamiento']:.4f} |")
    L += ["", "El fitness de \"aptitud curvas\" no es comparable con los demás (otra fórmula); por eso todas las corridas se comparan abajo con las mismas métricas.", "",
          "## 2. Variabilidad del mejor cromosoma entre semillas", "",
          f"Semillas: {', '.join(semillas)}. *Rango normalizado* = diferencia entre el valor máximo y el mínimo de las semillas, como fracción del rango de búsqueda (0 = todas iguales, 1 = de un extremo al otro).", "",
          "| Gen | " + " | ".join(semillas) + " | Media | Desv. est. | Rango normalizado |", "|---|" + "---|" * (len(semillas) + 3)]
    for v in var:
        L.append(f"| `{v['gen']}` | " + " | ".join(f"{x:g}" for x in v["valores"]) + f" | {v['media']:.3g} | {v['desv']:.3g} | {v['rango_norm']:.2f} |")
    L += ["", "## 3. Mismas métricas para todas las configuraciones", "",
          "### KITTI: 07 (entrenamiento de todas), 06 (validación; también entrenamiento de \"entrenado 07+06\") y 09 (prueba: nadie la usa para entrenar)", "",
          "| Configuración | ATE 07 (m) | ATE 06 (m) | ATE 09 (m) | RPE trasl. 09 (m) | Cobertura 09 | ATE 06 vs. Chris | ATE 09 vs. Chris |", "|---|---|---|---|---|---|---|---|"]
    vacio = {"ate": None, "rpe_t": None, "rpe_r": None, "cobertura": None}
    b6 = R["config. de Chris"]["kitti06"]["ate"]; b9 = R["config. de Chris"].get("kitti09", vacio)["ate"]
    pct = lambda x, b: "–" if x is None or b is None else f"{100*(x-b)/b:+.1f} %"
    for n, _ in configs:
        k7, k6, k9 = R[n]["kitti07"], R[n]["kitti06"], R[n].get("kitti09", vacio)
        es_base = n == "config. de Chris"
        L.append(f"| {n} | {f3(k7['ate'])} | {f3(k6['ate'])} | {f3(k9['ate'])} | {f3(k9['rpe_t'],4)} | {f3(k9['cobertura'])} | "
                 f"{'—' if es_base else pct(k6['ate'], b6)} | {'—' if es_base else pct(k9['ate'], b9)} |")
    for s in SESIONES:
        L += ["", f"### Carrito: {NOMBRE_SESION[s]} (`{s}`)", "",
              "| Configuración | Frames con pose | Recorrido (m) | Punto más lejano (m) | Distancia final (m) | Giro neto (°) |", "|---|---|---|---|---|---|"]
        for n, _ in configs:
            m = R[n][s]
            L.append(f"| {n} | {100*m['cobertura']:.1f} % | {m['recorrido_m']:.2f} | {m['mas_lejos_m']:.2f} | {m['final_m']:.2f} | {m['giro_deg']:+.0f} |")
    L += ["", f"## 4. Ganador por generalización (menor ATE en KITTI {prueba[-2:]}): **{ganador}**", ""]
    (AQUI / "resultados_semillas.md").write_text("\n".join(L) + "\n", encoding="utf-8")

    # --- figuras
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "serif", "font.size": 8, "savefig.dpi": 300})
    fig, ax = plt.subplots(figsize=(3.45, 2.8))
    y = np.arange(len(GENE_SPECS_AMPLIO))[::-1]
    colores = plt.cm.tab10(np.arange(len(runs)))
    for k, (n, _) in enumerate(runs):
        g = info_runs[n]["genes"]
        xs = [(g[gn] - lo) / (hi - lo) for gn, lo, hi, _ in GENE_SPECS_AMPLIO]
        ax.scatter(xs, y + (k - len(runs) / 2) * 0.09, s=10, color=colores[k], label=n, zorder=3,
                   marker="o" if n.startswith("semilla") else ("^" if "curvas" in n else "s"))
    ax.set_yticks(y); ax.set_yticklabels([gn for gn, *_ in GENE_SPECS_AMPLIO], fontsize=6.5, family="monospace")
    ax.set_xlim(-0.03, 1.03); ax.set_xlabel("Posición normalizada dentro del rango de búsqueda"); ax.grid(alpha=0.25)
    ax.legend(frameon=False, fontsize=6, loc="lower right", ncol=2, bbox_to_anchor=(1.0, 1.0))
    fig.savefig(AQUI / "fig_semillas_genes.png", bbox_inches="tight", pad_inches=0.03); plt.close(fig)

    fig, ax = plt.subplots(figsize=(3.45, 2.1))
    for k, n in enumerate(semillas):
        h = info_runs[n]["historia"]; ax.semilogy(range(len(h)), h, "o-", ms=2, lw=1, color=colores[k], label=n)
    ax.set_xlabel("Generación"); ax.set_ylabel("Mejor fitness (escala log)"); ax.grid(alpha=0.25); ax.legend(frameon=False, fontsize=6.5)
    fig.savefig(AQUI / "fig_semillas_convergencia.png", bbox_inches="tight", pad_inches=0.03); plt.close(fig)
    print("ok", AQUI / "resultados_semillas.md", "| ganador:", ganador)


if __name__ == "__main__":
    main()
