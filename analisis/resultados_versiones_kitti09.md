# Comparación de versiones en KITTI 09 (prueba final: ningún AG la usa para entrenar)

Secuencia KITTI 09: 1591 frames, 1705.1 m. Cada versión usa su propio `visual_odometry.py`; solo se fijan igual para todas las constantes de escala de la escena (ver `comparar_versiones_kitti.py`).

| Versión | Commit | Fitness | ATE (m) | ATE / recorrido | RPE trasl. (m) | RPE rot. (°) | Cobertura | ATE vs. antes del AG |
|---|---|---|---|---|---|---|---|---|
| Antes del AG | `b049107` | 18.862 | 18.781 | 1.10 % | 0.0592 | 0.2158 | 1.000 | — |
| AG en GitHub (copia vieja) | `ff52825` | 66.929 | 59.500 | 3.49 % | 0.8075 | 0.5932 | 0.950 | +216.8 % |
| AG unificado (local) | `7ece09a` | 49.255 | 46.186 | 2.71 % | 0.5705 | 0.5305 | 0.975 | +145.9 % |
