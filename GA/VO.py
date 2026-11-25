"""
GA/VO.py - Puente entre el algoritmo genetico y la odometria del carrito.

Antes este archivo era una COPIA de visual_odometry.py. Las dos versiones se
separaron (la copia truncaba la disparidad, no usaba la posicion subpixel ni
el filtro PNP_Z_MAX) y el AG terminaba optimizando un codigo distinto al que
corre en el carrito. Ahora el AG usa directamente visual_odometry.VisualOdometry.

Aqui solo queda DEFAULT_VO_PARAMS: la linea base del AG en la escala de KITTI.
Los valores que dependen de la escena (camara a 1.65 m del piso, 537 mm de
base estereo, un auto que avanza hasta ~2.5 m por frame) son distintos a los
del carrito; los demas son los que el AG busca optimizar.
"""
import sys
from pathlib import Path

# visual_odometry.py vive en la raiz del repo (un nivel arriba de GA/)
_RAIZ = str(Path(__file__).resolve().parent.parent)
if _RAIZ not in sys.path:
    sys.path.insert(0, _RAIZ)

from visual_odometry import VisualOdometry, default_params  # noqa: E402,F401


# ==================================================================
#  Linea base del AG (escala KITTI, en mm)
# ==================================================================
DEFAULT_VO_PARAMS = {
    # --- Genes: los que el AG optimiza (ver optimize_ga.GENE_SPECS) ---
    # ORB
    "orb_nfeatures":     1500,
    "orb_scaleFactor":   1.2,
    "orb_nlevels":       6,
    "orb_edgeThreshold": 19,      # acoplado a orb_patchSize
    "orb_patchSize":     19,
    "orb_fastThreshold": 10,
    # Matching y deproyeccion
    "lowe_ratio":        0.75,
    "disp_min":          2.0,
    # PnP RANSAC
    "pnp_iterations":    200,
    "pnp_reproj_err":    2.0,
    "min_pnp_matches":   12,      # acoplado a min_pnp_inliers
    "min_pnp_inliers":   12,
    # Piso
    "floor_band":        0.35,
    "floor_ransac_mm":   40.0,

    # --- Fijos que dependen de la escena (auto KITTI, no carrito) ---
    "jump_max_trans":    2500.0,  # mm/frame (carrito: 300)
    "jump_max_rot":      20.0,    # grados/frame (carrito: 30)
    "floor_z_max":       15000.0, # mm (carrito: 2000)
    # Filtro de puntos lejanos en el PnP. En el carrito son 5 m porque con
    # 59 mm de base el error de profundidad crece rapido; con los 537 mm de
    # KITTI casi toda la escena util esta mas lejos, asi que aqui va apagado
    # (igual que en las corridas del AG del 15-nov-2026).
    "pnp_z_max":         float("inf"),

    # --- Fijos iguales al carrito ---
    "max_fallos":        5,
    "use_planar":        True,
    "floor_min_ratio":   0.4,
    "floor_max_tries":   30,
    "floor_disp_min":    2.0,
    "use_icp":           False,
    "use_loop_closure":  False,
    # Sin nube sparse: ahorra RAM y tiempo en cada evaluacion
    "store_frame_points": False,
}
