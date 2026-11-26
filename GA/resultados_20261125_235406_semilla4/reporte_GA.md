# Reporte del algoritmo genetico (2026-11-26 00:29)

## Resultado

| Configuracion | Fitness | ATE (m) | RPE trasl. (m) | RPE rot. (grados) | Cobertura |
|---|---|---|---|---|---|
| linea base (DEFAULT_VO_PARAMS) | 6.1820 | 6.0751 | 0.0851 | 0.2178 | 1.000 |
| **mejor de esta corrida** | **1.6701** | 1.6166 | 0.0336 | 0.1987 | 1.000 |

Todas las filas se evaluaron en esta corrida, con los mismos frames y el mismo codigo, asi que son comparables entre si. Aptitud "estandar": Fitness = (ATE + RPE_trasl + 0.1 * RPE_rot) / cobertura^2, RPE sobre tramos de 1 frame(s); menor es mejor.

- Semilla: 4. Poblacion sembrada con corridas previas: no.

## Tiempo

- Limite pedido: 40 min. Tiempo real total: **35.4 min** (AG: 35.1 min; el resto es medicion y carga).
- Fin: corte por reloj tras la generacion 14: la siguiente (~207 s) no cabia en el limite.
- Evaluaciones: 474 (24 invalidas por cobertura < 50 % o error).

## Calculo del presupuesto

- Equipo: 12th Gen Intel(R) Core(TM) i9-12900H, 20 hilos logicos, RAM libre 31.0 de 38.9 GB.
- Medicion en un solo proceso sobre 120 frames: 20.5 ms/frame con los parametros base y 48.4 ms/frame con el caso pesado (3000 esquinas, 10 niveles, 500 iteraciones de PnP).
- Tiempo planeado por frame en paralelo: 61.8 ms (0.35 base + 0.65 pesado, por 1.6 de perdida al usar todos los nucleos).
- Frames en RAM: 1.40 GB (1.30 MB por frame), una sola copia compartida por todos los workers (fork). Memoria por worker: 0.50 GB. Workers: 20 (CPU permite 20, RAM permite 41).
- Plan elegido: 1101 frames, poblacion 40, 14 generaciones estimadas (se siguen corriendo generaciones mientras quepan en el limite), ~68 s por evaluacion, total estimado 34.5 min de 35.2 planeables (88% del limite).
- Real: generacion 0 en 174 s; las demas en promedio 138 s (estimado 136 s).

| Frames | Poblacion | Generaciones que caben | Total estimado (min) |
|---|---|---|---|
| 1101 | 40 | 14 | 34.5 |
| 1101 | 20 | 29 | 34.5 |
| 800 | 40 | 20 | 35.0 |
| 800 | 20 | 41 | 35.0 |
| 550 | 40 | 29 | 34.3 |
| 550 | 20 | 60 | 34.9 |
| 300 | 40 | 55 | 34.9 |
| 300 | 20 | 112 | 35.2 |

## Configuracion del AG

- Cruce SBX (eta 15, prob. 0.75), mutacion polinomial (eta 20, indpb 0.25, prob. 0.35), torneo de 3, elitismo de 2, semilla 4.
- Secuencias de entrenamiento: KITTI 07.
- Rangos de busqueda: ampliados (--amplio).
- Poblacion inicial sembrada con: linea base (DEFAULT_VO_PARAMS).

## Convergencia

| Gen | Evaluados | Mejor fitness | ATE (m) | Fitness medio | Validos | Tiempo (s) |
|---|---|---|---|---|---|---|
| 0 | 40 | 3.0643 | 2.9732 | 69.7464 | 22/40 | 174 |
| 1 | 28 | 3.0643 | 2.9732 | 60.3709 | 34/40 | 126 |
| 2 | 32 | 2.3852 | 2.3081 | 22.8811 | 40/40 | 182 |
| 3 | 36 | 2.0373 | 1.9622 | 5.8494 | 40/40 | 207 |
| 4 | 31 | 2.0373 | 1.9622 | 4.7138 | 40/40 | 193 |
| 5 | 32 | 1.9165 | 1.8364 | 3.8154 | 40/40 | 196 |
| 6 | 29 | 1.8453 | 1.7676 | 3.7238 | 40/40 | 154 |
| 7 | 33 | 1.7481 | 1.6692 | 3.1160 | 40/40 | 146 |
| 8 | 27 | 1.7481 | 1.6692 | 3.0261 | 40/40 | 110 |
| 9 | 32 | 1.6983 | 1.6463 | 2.3803 | 40/40 | 125 |
| 10 | 33 | 1.6934 | 1.6423 | 2.4266 | 40/40 | 111 |
| 11 | 32 | 1.6934 | 1.6423 | 2.3522 | 39/40 | 100 |
| 12 | 28 | 1.6934 | 1.6423 | 2.1071 | 40/40 | 91 |
| 13 | 33 | 1.6934 | 1.6423 | 2.5026 | 40/40 | 100 |
| 14 | 28 | 1.6701 | 1.6166 | 1.8804 | 40/40 | 89 |

## Hiperparametros

| Parametro | Base | Mejor | Rango de busqueda | Nota |
|---|---|---|---|---|
| `orb_nfeatures` | 1500 | **3032** | 200 - 4000 |  |
| `orb_scaleFactor` | 1.2 | **1.6426** | 1.05 - 2 |  |
| `orb_nlevels` | 6 | **11** | 1 - 12 |  |
| `orb_patchSize` | 19 | **58** | 9 - 63 |  |
| `orb_fastThreshold` | 10 | **36** | 3 - 50 |  |
| `lowe_ratio` | 0.75 | **0.5053** | 0.4 - 0.95 |  |
| `disp_min` | 2.0 | **4.3409** | 0.5 - 40 |  |
| `pnp_iterations` | 200 | **80** | 50 - 1000 |  |
| `pnp_reproj_err` | 2.0 | **3.3399** | 0.3 - 10 |  |
| `min_pnp_inliers` | 12 | **10** | 6 - 100 |  |
| `floor_band` | 0.35 | **0.3087** | 0.1 - 0.6 |  |
| `floor_ransac_mm` | 40.0 | **146.3682** | 5 - 150 | en el limite superior |

Acoplados: `orb_edgeThreshold` = `orb_patchSize` y `min_pnp_matches` = `min_pnp_inliers`. Un valor pegado al limite sugiere que el optimo puede estar fuera del rango.

## Los 5 mejores

| # | Fitness | ATE (m) | Parametros |
|---|---|---|---|
| 1 | 1.6701 | 1.6166 | orb_nfeatures=3032, orb_scaleFactor=1.6426, orb_nlevels=11, orb_patchSize=58, orb_fastThreshold=36, lowe_ratio=0.5053, disp_min=4.3409, pnp_iterations=80, pnp_reproj_err=3.3399, min_pnp_inliers=10, floor_band=0.3087, floor_ransac_mm=146.3682 |
| 2 | 1.6934 | 1.6423 | orb_nfeatures=2781, orb_scaleFactor=1.7131, orb_nlevels=12, orb_patchSize=59, orb_fastThreshold=44, lowe_ratio=0.4987, disp_min=4.3478, pnp_iterations=53, pnp_reproj_err=3.3701, min_pnp_inliers=30, floor_band=0.3271, floor_ransac_mm=148.1398 |
| 3 | 1.6976 | 1.6456 | orb_nfeatures=2787, orb_scaleFactor=1.7428, orb_nlevels=11, orb_patchSize=58, orb_fastThreshold=36, lowe_ratio=0.5003, disp_min=5.2748, pnp_iterations=52, pnp_reproj_err=3.4179, min_pnp_inliers=26, floor_band=0.2875, floor_ransac_mm=148.9813 |
| 4 | 1.6976 | 1.6456 | orb_nfeatures=2787, orb_scaleFactor=1.7428, orb_nlevels=11, orb_patchSize=58, orb_fastThreshold=36, lowe_ratio=0.5003, disp_min=5.2748, pnp_iterations=115, pnp_reproj_err=3.4179, min_pnp_inliers=26, floor_band=0.2875, floor_ransac_mm=148.9763 |
| 5 | 1.6976 | 1.6456 | orb_nfeatures=2787, orb_scaleFactor=1.7428, orb_nlevels=11, orb_patchSize=58, orb_fastThreshold=36, lowe_ratio=0.5003, disp_min=5.2748, pnp_iterations=114, pnp_reproj_err=3.4179, min_pnp_inliers=26, floor_band=0.2875, floor_ransac_mm=148.9796 |

## Archivos

- `best_vo_params.json`: mejor individuo.
- `ga_history.csv`: una fila por generacion.
- `individuos.csv`: todas las evaluaciones, con sus parametros.
