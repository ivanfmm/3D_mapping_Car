# Comparación de versiones en KITTI 06 (validación: el AG nunca la vio)

Secuencia KITTI 06: 1101 frames, 1232.9 m. Cada versión usa su propio `visual_odometry.py`; solo se fijan igual para todas las constantes de escala de la escena (ver `comparar_versiones_kitti.py`).

| Versión | Commit | Fitness | ATE (m) | ATE / recorrido | RPE trasl. (m) | RPE rot. (°) | Cobertura | ATE vs. antes del AG |
|---|---|---|---|---|---|---|---|---|
| Antes del AG | `b049107` | 13.268 | 13.155 | 1.07 % | 0.0989 | 0.1409 | 1.000 | — |
| AG en GitHub (copia vieja) | `ff52825` | 158.521 | 99.642 | 8.08 % | 1.6037 | 0.2380 | 0.799 | +657.4 % |
| AG unificado (local) | `7ece09a` | 17.842 | 16.212 | 1.31 % | 0.5931 | 0.1515 | 0.971 | +23.2 % |
