# Reporte del algoritmo genetico (2026-11-25 23:18)

## Resultado

| Configuracion | Fitness | ATE (m) | RPE trasl. (m) | RPE rot. (grados) | Cobertura |
|---|---|---|---|---|---|
| linea base (DEFAULT_VO_PARAMS) | 6.1820 | 6.0751 | 0.0851 | 0.2178 | 1.000 |
| **mejor de esta corrida** | **1.4698** | 1.4201 | 0.0298 | 0.1991 | 1.000 |

Todas las filas se evaluaron en esta corrida, con los mismos frames y el mismo codigo, asi que son comparables entre si. Aptitud "estandar": Fitness = (ATE + RPE_trasl + 0.1 * RPE_rot) / cobertura^2, RPE sobre tramos de 1 frame(s); menor es mejor.

- Semilla: 2. Poblacion sembrada con corridas previas: no.

## Tiempo

- Limite pedido: 40 min. Tiempo real total: **34.5 min** (AG: 34.1 min; el resto es medicion y carga).
- Fin: corte por reloj tras la generacion 12: la siguiente (~241 s) no cabia en el limite.
- Evaluaciones: 423 (21 invalidas por cobertura < 50 % o error).

## Calculo del presupuesto

- Equipo: 12th Gen Intel(R) Core(TM) i9-12900H, 20 hilos logicos, RAM libre 30.0 de 38.9 GB.
- Medicion en un solo proceso sobre 120 frames: 20.9 ms/frame con los parametros base y 50.7 ms/frame con el caso pesado (3000 esquinas, 10 niveles, 500 iteraciones de PnP).
- Tiempo planeado por frame en paralelo: 64.5 ms (0.35 base + 0.65 pesado, por 1.6 de perdida al usar todos los nucleos).
- Frames en RAM: 1.40 GB (1.30 MB por frame), una sola copia compartida por todos los workers (fork). Memoria por worker: 0.50 GB. Workers: 20 (CPU permite 20, RAM permite 40).
- Plan elegido: 1101 frames, poblacion 40, 13 generaciones estimadas (se siguen corriendo generaciones mientras quepan en el limite), ~71 s por evaluacion, total estimado 33.6 min de 35.2 planeables (88% del limite).
- Real: generacion 0 en 180 s; las demas en promedio 156 s (estimado 142 s).

| Frames | Poblacion | Generaciones que caben | Total estimado (min) |
|---|---|---|---|
| 1101 | 40 | 13 | 33.6 |
| 1101 | 20 | 28 | 34.8 |
| 800 | 40 | 19 | 34.8 |
| 800 | 20 | 39 | 34.8 |
| 550 | 40 | 28 | 34.6 |
| 550 | 20 | 58 | 35.2 |
| 300 | 40 | 53 | 35.1 |
| 300 | 20 | 107 | 35.1 |

## Configuracion del AG

- Cruce SBX (eta 15, prob. 0.75), mutacion polinomial (eta 20, indpb 0.25, prob. 0.35), torneo de 3, elitismo de 2, semilla 2.
- Secuencias de entrenamiento: KITTI 07.
- Rangos de busqueda: ampliados (--amplio).
- Poblacion inicial sembrada con: linea base (DEFAULT_VO_PARAMS).

## Convergencia

| Gen | Evaluados | Mejor fitness | ATE (m) | Fitness medio | Validos | Tiempo (s) |
|---|---|---|---|---|---|---|
| 0 | 40 | 2.3562 | 2.2940 | 76.8291 | 22/40 | 180 |
| 1 | 31 | 1.6870 | 1.6382 | 39.2425 | 39/40 | 179 |
| 2 | 34 | 1.6870 | 1.6382 | 8.1503 | 38/40 | 217 |
| 3 | 31 | 1.5984 | 1.5481 | 2.9350 | 40/40 | 241 |
| 4 | 34 | 1.5689 | 1.5189 | 2.0998 | 40/40 | 234 |
| 5 | 27 | 1.5398 | 1.4898 | 1.9961 | 40/40 | 119 |
| 6 | 30 | 1.5398 | 1.4898 | 2.2580 | 40/40 | 134 |
| 7 | 36 | 1.5359 | 1.4832 | 4.6135 | 40/40 | 140 |
| 8 | 30 | 1.5156 | 1.4649 | 1.9046 | 40/40 | 120 |
| 9 | 29 | 1.4917 | 1.4417 | 1.6458 | 40/40 | 119 |
| 10 | 33 | 1.4698 | 1.4201 | 1.9535 | 40/40 | 119 |
| 11 | 36 | 1.4698 | 1.4201 | 2.5461 | 40/40 | 126 |
| 12 | 32 | 1.4698 | 1.4201 | 1.7101 | 40/40 | 119 |

## Hiperparametros

| Parametro | Base | Mejor | Rango de busqueda | Nota |
|---|---|---|---|---|
| `orb_nfeatures` | 1500 | **3943** | 200 - 4000 | en el limite superior |
| `orb_scaleFactor` | 1.2 | **1.6551** | 1.05 - 2 |  |
| `orb_nlevels` | 6 | **8** | 1 - 12 |  |
| `orb_patchSize` | 19 | **53** | 9 - 63 |  |
| `orb_fastThreshold` | 10 | **47** | 3 - 50 |  |
| `lowe_ratio` | 0.75 | **0.4422** | 0.4 - 0.95 |  |
| `disp_min` | 2.0 | **7.474** | 0.5 - 40 |  |
| `pnp_iterations` | 200 | **73** | 50 - 1000 | en el limite inferior |
| `pnp_reproj_err` | 2.0 | **2.6879** | 0.3 - 10 |  |
| `min_pnp_inliers` | 12 | **31** | 6 - 100 |  |
| `floor_band` | 0.35 | **0.1008** | 0.1 - 0.6 | en el limite inferior |
| `floor_ransac_mm` | 40.0 | **86.1868** | 5 - 150 |  |

Acoplados: `orb_edgeThreshold` = `orb_patchSize` y `min_pnp_matches` = `min_pnp_inliers`. Un valor pegado al limite sugiere que el optimo puede estar fuera del rango.

## Los 5 mejores

| # | Fitness | ATE (m) | Parametros |
|---|---|---|---|
| 1 | 1.4698 | 1.4201 | orb_nfeatures=3943, orb_scaleFactor=1.6551, orb_nlevels=8, orb_patchSize=53, orb_fastThreshold=47, lowe_ratio=0.4422, disp_min=7.474, pnp_iterations=73, pnp_reproj_err=2.6879, min_pnp_inliers=31, floor_band=0.1008, floor_ransac_mm=86.1868 |
| 2 | 1.4698 | 1.4201 | orb_nfeatures=3943, orb_scaleFactor=1.6551, orb_nlevels=8, orb_patchSize=53, orb_fastThreshold=47, lowe_ratio=0.4422, disp_min=7.474, pnp_iterations=102, pnp_reproj_err=2.6879, min_pnp_inliers=22, floor_band=0.1008, floor_ransac_mm=85.9089 |
| 3 | 1.4712 | 1.4215 | orb_nfeatures=3942, orb_scaleFactor=1.6551, orb_nlevels=8, orb_patchSize=53, orb_fastThreshold=47, lowe_ratio=0.4422, disp_min=7.474, pnp_iterations=102, pnp_reproj_err=2.6879, min_pnp_inliers=22, floor_band=0.1008, floor_ransac_mm=85.9089 |
| 4 | 1.4917 | 1.4417 | orb_nfeatures=3936, orb_scaleFactor=1.6551, orb_nlevels=8, orb_patchSize=53, orb_fastThreshold=47, lowe_ratio=0.4422, disp_min=7.4726, pnp_iterations=102, pnp_reproj_err=2.2107, min_pnp_inliers=27, floor_band=0.1134, floor_ransac_mm=85.9089 |
| 5 | 1.4932 | 1.4424 | orb_nfeatures=3848, orb_scaleFactor=1.6551, orb_nlevels=8, orb_patchSize=53, orb_fastThreshold=47, lowe_ratio=0.4422, disp_min=7.4722, pnp_iterations=102, pnp_reproj_err=3.0058, min_pnp_inliers=22, floor_band=0.1453, floor_ransac_mm=85.9089 |

## Archivos

- `best_vo_params.json`: mejor individuo.
- `ga_history.csv`: una fila por generacion.
- `individuos.csv`: todas las evaluaciones, con sus parametros.
