# Comparación de versiones en KITTI 07

Secuencia KITTI 07: 1101 frames, 694.7 m. Cada versión usa su propio `visual_odometry.py`; solo se fijan igual para todas las constantes de escala de la escena (ver `comparar_versiones_kitti.py`).

| Versión | Commit | Fitness | ATE (m) | ATE / recorrido | RPE trasl. (m) | RPE rot. (°) | Cobertura | ATE vs. antes del AG |
|---|---|---|---|---|---|---|---|---|
| Antes del AG | `b049107` | 4.218 | 4.117 | 0.59 % | 0.0804 | 0.2068 | 1.000 | — |
| AG en GitHub (copia vieja) | `ff52825` | 9.810 | 9.700 | 1.40 % | 0.0845 | 0.2526 | 1.000 | +135.6 % |
| AG unificado (local) | `7ece09a` | 1.516 | 1.464 | 0.21 % | 0.0315 | 0.2007 | 1.000 | -64.4 % |
