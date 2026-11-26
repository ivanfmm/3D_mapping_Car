"""
diagnostico_overfitting.py - Por que el AG del 24-nov sobreajusta a KITTI 07.

Corre la odometria frame por frame con la configuracion de Chris y con el AG unificado del
24-nov (GA/resultados_20261124_213232) en KITTI 07 (entrenamiento) y 06 (validacion), y registra
en cada frame:
  - esquinas ORB detectadas
  - puntos que llegan a PnP (emparejados y con profundidad valida) e inliers de RANSAC
  - si el frame fallo (sin pose)
  - error de traslacion del movimiento entre frames contra la trayectoria real (m)
  - brillo medio y textura (varianza del Laplaciano) de la imagen

Uso (desde la raiz del repo):  python analisis/diagnostico_overfitting.py
Escribe analisis/diagnostico_overfitting.md, .json y fig_diagnostico_overfitting.png
"""
import contextlib, io, json, sys
import multiprocessing as mp
from pathlib import Path
import numpy as np
import cv2

AQUI = Path(__file__).resolve().parent
REPO = AQUI.parent
GA = REPO / "GA"
sys.path.insert(0, str(GA)); sys.path.insert(0, str(REPO))
import VO                      # noqa: E402  linea base y escala de KITTI
import visual_odometry as vom  # noqa: E402

GENES = ["orb_nfeatures", "orb_scaleFactor", "orb_nlevels", "orb_patchSize", "orb_fastThreshold",
         "lowe_ratio", "disp_min", "pnp_iterations", "pnp_reproj_err", "min_pnp_inliers",
         "floor_band", "floor_ransac_mm"]
AG = json.load(open(GA / "resultados_20261124_213232" / "best_vo_params.json"))["best_params"]
CONFIGS = {"Chris": dict(vom.PERFIL_INICIALES, floor_ransac_mm=40.0),
           "AG 24-nov": {k: AG[k] for k in GENES}}
UMBRAL_ERROR = 0.5   # m: error de un solo paso que se considera "salto"


def params_kitti(genes):
    p = dict(VO.DEFAULT_VO_PARAMS); p.update(genes)
    p["orb_edgeThreshold"] = p["orb_patchSize"]; p["min_pnp_matches"] = p["min_pnp_inliers"]
    return p


def correr(job):
    nombre, seq = job
    cv2.setNumThreads(1)
    from evaluator import KITTIDatasetCache
    disp = GA / ("disparidad" if seq == "07" else f"disparidad_{seq}")
    with contextlib.redirect_stdout(io.StringIO()):
        c = KITTIDatasetCache(GA / seq, disp, GA / f"{seq}.txt", 0, 1101)
    vo = vom.VisualOdometry(c.Q, c.K, params=params_kitti(CONFIGS[nombre]), verbose=False)

    reg = {"kp": [], "pnp_pts": [], "inliers": []}
    orb_real = vo.orb

    class OrbEspia:                                   # cuenta esquinas por frame
        def detectAndCompute(self, img, mask):
            kp, des = orb_real.detectAndCompute(img, mask)
            reg["_kp"] = len(kp) if kp else 0
            return kp, des
    vo.orb = OrbEspia()
    pnp_real = cv2.solvePnPRansac

    def pnp_espia(obj, img, *a, **k):                 # cuenta puntos e inliers de PnP
        out = pnp_real(obj, img, *a, **k)
        reg["_pts"] = len(obj)
        reg["_inl"] = 0 if out[3] is None else len(out[3])
        return out
    vom.cv2.solvePnPRansac = pnp_espia

    falla, brillo, textura = [], [], []
    for i in range(c.total_frames):
        reg["_kp"] = reg["_pts"] = reg["_inl"] = 0
        g = c.frames_gray[i]
        r = vo.update(g, c.disparities[i], frame_idx=c.frame_ids[i])
        reg["kp"].append(reg["_kp"]); reg["pnp_pts"].append(reg["_pts"]); reg["inliers"].append(reg["_inl"])
        falla.append(i > 0 and r is None)
        brillo.append(float(g.mean())); textura.append(float(cv2.Laplacian(g, cv2.CV_64F).var()))
    vom.cv2.solvePnPRansac = pnp_real

    # error de traslacion de cada paso (pose i-1 -> i) contra la trayectoria real, en metros
    P = vo.get_all_poses()
    err = [np.nan] * c.total_frames
    for i in range(1, c.total_frames):
        a, b = c.frame_ids[i - 1], c.frame_ids[i]
        if a in P and b in P:
            rel_e = np.linalg.inv(P[a]) @ P[b]; rel_e[:3, 3] /= 1000.0
            rel_g = np.linalg.inv(c.gt_poses[i - 1]) @ c.gt_poses[i]
            err[i] = float(np.linalg.norm(rel_e[:3, 3] - rel_g[:3, 3]))
    return nombre, seq, dict(kp=reg["kp"], pnp_pts=reg["pnp_pts"], inliers=reg["inliers"], falla=falla,
                             error_paso=err, brillo=brillo, textura=textura)


def resumen(d):
    kp, inl, err = np.array(d["kp"]), np.array(d["inliers"]), np.array(d["error_paso"], float)
    falla = np.array(d["falla"])
    ok = ~np.isnan(err)
    saltos = ok & (err > UMBRAL_ERROR)
    return dict(kp_mediana=float(np.median(kp)), inliers_mediana=float(np.median(inl[inl > 0])) if (inl > 0).any() else 0.0,
                frames_fallidos=int(falla.sum()), saltos=int(saltos.sum()),
                error_paso_mediana=float(np.nanmedian(err)), error_paso_p99=float(np.nanpercentile(err, 99)),
                inliers_en_saltos=float(np.median(inl[saltos])) if saltos.any() else None,
                suma_error_saltos=float(err[saltos].sum()), suma_error_total=float(np.nansum(err)))


def main():
    jobs = [(n, s) for n in CONFIGS for s in ("07", "06")]
    with mp.get_context("fork").Pool(4) as pool:
        res = pool.map(correr, jobs)
    D = {(n, s): d for n, s, d in res}
    R = {f"{n}|{s}": resumen(D[(n, s)]) for n, s in D}

    # textura de las imagenes por secuencia y relacion con los fallos del AG
    tex = {s: float(np.median(D[("Chris", s)]["textura"])) for s in ("07", "06")}
    bri = {s: float(np.median(D[("Chris", s)]["brillo"])) for s in ("07", "06")}
    ag6 = D[("AG 24-nov", "06")]
    t6 = np.array(ag6["textura"]); f6 = np.array(ag6["falla"]); e6 = np.array(ag6["error_paso"], float)
    problema = f6 | (np.nan_to_num(e6) > UMBRAL_ERROR)
    tex_problema = float(np.median(t6[problema])) if problema.any() else None
    tex_resto = float(np.median(t6[~problema]))
    kp6 = np.array(ag6["kp"]); kpc6 = np.array(D[("Chris", "06")]["kp"])

    json.dump({"umbral_salto_m": UMBRAL_ERROR, "resumen": R, "textura_mediana": tex, "brillo_mediano": bri,
               "ag06_textura_frames_problema": tex_problema, "ag06_textura_resto": tex_resto,
               "por_frame": {f"{n}|{s}": D[(n, s)] for n, s in D}},
              open(AQUI / "diagnostico_overfitting.json", "w"), default=float)

    f = lambda x, n=2: "–" if x is None else f"{x:.{n}f}"
    L = ["# Diagnóstico: por qué el AG del 24-nov sobreajusta a KITTI 07", "",
         "Generado por `analisis/diagnostico_overfitting.py`. Configuración de Chris contra el AG unificado del 24-nov "
         "(`GA/resultados_20261124_213232`), frame por frame, en KITTI 07 (entrenamiento) y 06 (validación). "
         f"Un *salto* es un paso con más de {UMBRAL_ERROR} m de error de traslación contra la trayectoria real.", "",
         "| | Chris 07 | AG 07 | Chris 06 | AG 06 |", "|---|---|---|---|---|"]
    filas = [("Esquinas ORB por frame (mediana)", "kp_mediana", 0), ("Inliers de PnP (mediana)", "inliers_mediana", 0),
             ("Frames fallidos (sin pose)", "frames_fallidos", 0), (f"Saltos (> {UMBRAL_ERROR} m en un paso)", "saltos", 0),
             ("Error por paso, mediana (m)", "error_paso_mediana", 3), ("Error por paso, percentil 99 (m)", "error_paso_p99", 3),
             ("Inliers en los saltos (mediana)", "inliers_en_saltos", 0),
             ("Error acumulado en los saltos (m)", "suma_error_saltos", 1), ("Error acumulado total (m)", "suma_error_total", 1)]
    for et, k, n in filas:
        L.append(f"| {et} | " + " | ".join(f(R[f'{c}|{s}'][k], n) for c, s in
                                            (("Chris", "07"), ("AG 24-nov", "07"), ("Chris", "06"), ("AG 24-nov", "06"))) + " |")
    L += ["", "| Imágenes | KITTI 07 | KITTI 06 |", "|---|---|---|",
          f"| Brillo medio (mediana) | {bri['07']:.1f} | {bri['06']:.1f} |",
          f"| Textura (varianza del Laplaciano, mediana) | {tex['07']:.0f} | {tex['06']:.0f} |", "",
          f"En la 06, los frames donde el AG falla o salta tienen textura mediana {f(tex_problema,0)}, contra {f(tex_resto,0)} en el resto.", ""]
    (AQUI / "diagnostico_overfitting.md").write_text("\n".join(L) + "\n", encoding="utf-8")

    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "serif", "font.size": 8, "savefig.dpi": 300})
    fig, ax = plt.subplots(3, 1, figsize=(3.45, 4.2), sharex=True)
    x = np.arange(len(kp6))
    ax[0].plot(x, kpc6, color="#d9822b", lw=0.8, label="Chris"); ax[0].plot(x, kp6, color="#1f5fa8", lw=0.8, label="AG 24-nov")
    ax[0].set_ylabel("Esquinas ORB"); ax[0].legend(frameon=False, fontsize=6.5, ncol=2, loc="lower left", bbox_to_anchor=(0, 1.0))
    ax[1].plot(x, np.array(D[("Chris", "06")]["inliers"]), color="#d9822b", lw=0.8)
    ax[1].plot(x, np.array(ag6["inliers"]), color="#1f5fa8", lw=0.8); ax[1].set_ylabel("Inliers PnP")
    ax[1].axhline(AG["min_pnp_inliers"], color="#b03a2e", ls="--", lw=0.7)
    ax[1].text(len(kp6) - 5, AG["min_pnp_inliers"] + 30, f"mínimo del AG ({AG['min_pnp_inliers']})", color="#b03a2e",
               fontsize=6.5, ha="right", bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=1))
    ec = np.array(D[("Chris", "06")]["error_paso"], float)
    ax[2].semilogy(x, ec, color="#d9822b", lw=0.8); ax[2].semilogy(x, e6, color="#1f5fa8", lw=0.8)
    ax[2].axhline(UMBRAL_ERROR, color="#b03a2e", ls="--", lw=0.7)
    fl = np.where(f6)[0]
    ax[2].scatter(fl, np.full(len(fl), 3.0), marker="|", color="#b03a2e", s=20, label="frame fallido (AG)")
    ax[2].set_ylabel("Error por paso (m)"); ax[2].set_xlabel("Frame de KITTI 06"); ax[2].legend(frameon=False, fontsize=6.5, loc="lower right")
    for a in ax:
        a.grid(alpha=0.25)
    fig.savefig(AQUI / "fig_diagnostico_overfitting.png", bbox_inches="tight", pad_inches=0.03)
    print((AQUI / "diagnostico_overfitting.md").read_text())


if __name__ == "__main__":
    main()
