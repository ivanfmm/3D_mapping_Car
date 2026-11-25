# Reporte del algoritmo genetico (2026-11-24 22:26)

## Resultado

| Configuracion | Fitness | ATE (m) | RPE trasl. (m) | RPE rot. (grados) | Cobertura |
|---|---|---|---|---|---|
| linea base (DEFAULT_VO_PARAMS) | 6.1820 | 6.0751 | 0.0851 | 0.2178 | 1.000 |
| **mejor de esta corrida** | **1.5155** | 1.4637 | 0.0317 | 0.2007 | 1.000 |

Todas las filas se evaluaron en esta corrida, con los mismos frames y el mismo codigo, asi que son comparables entre si. Fitness = (ATE + RPE_trasl + 0.1 * RPE_rot) / cobertura^2; menor es mejor.

## Tiempo

- Limite pedido: 60 min. Tiempo real total: **53.8 min** (AG: 53.4 min; el resto es medicion y carga).
- Fin: corte por reloj tras la generacion 20: la siguiente (~196 s) no cabia en el limite.
- Evaluaciones: 672 (16 invalidas por cobertura < 50 % o error).

## Calculo del presupuesto

- Equipo: 12th Gen Intel(R) Core(TM) i9-12900H, 20 hilos logicos, RAM libre 20.7 de 38.9 GB.
- Medicion en un solo proceso sobre 120 frames: 21.8 ms/frame con los parametros base y 51.7 ms/frame con el caso pesado (3000 esquinas, 10 niveles, 500 iteraciones de PnP).
- Tiempo planeado por frame en paralelo: 65.9 ms (0.35 base + 0.65 pesado, por 1.6 de perdida al usar todos los nucleos).
- Frames en RAM: 1.40 GB (1.30 MB por frame), una sola copia compartida por todos los workers (fork). Memoria por worker: 0.50 GB. Workers: 20 (CPU permite 20, RAM permite 27).
- Plan elegido: 1101 frames, poblacion 40, 20 generaciones estimadas (se siguen corriendo generaciones mientras quepan en el limite), ~73 s por evaluacion, total estimado 51.3 min de 52.8 planeables (88% del limite).
- Real: generacion 0 en 179 s; las demas en promedio 151 s (estimado 145 s).

| Frames | Poblacion | Generaciones que caben | Total estimado (min) |
|---|---|---|---|
| 1101 | 40 | 20 | 51.3 |
| 1101 | 20 | 42 | 52.5 |
| 800 | 40 | 28 | 51.4 |
| 800 | 20 | 58 | 52.3 |
| 550 | 40 | 42 | 52.3 |
| 550 | 20 | 85 | 52.3 |
| 300 | 40 | 78 | 52.3 |
| 300 | 20 | 158 | 52.7 |

## Configuracion del AG

- Cruce SBX (eta 15, prob. 0.75), mutacion polinomial (eta 20, indpb 0.25, prob. 0.35), torneo de 3, elitismo de 2, semilla 42.
- Rangos de busqueda: ampliados (--amplio).
- Poblacion inicial sembrada con: linea base (DEFAULT_VO_PARAMS).

## Convergencia

| Gen | Evaluados | Mejor fitness | ATE (m) | Fitness medio | Validos | Tiempo (s) |
|---|---|---|---|---|---|---|
| 0 | 40 | 4.7306 | 4.6102 | 60.4034 | 25/40 | 179 |
| 1 | 30 | 2.8165 | 2.7383 | 35.1207 | 39/40 | 182 |
| 2 | 32 | 2.7514 | 2.5481 | 6.5250 | 40/40 | 196 |
| 3 | 34 | 2.4223 | 2.3434 | 4.4407 | 40/40 | 195 |
| 4 | 31 | 1.8571 | 1.8042 | 3.8748 | 40/40 | 176 |
| 5 | 31 | 1.8571 | 1.8042 | 2.7639 | 40/40 | 188 |
| 6 | 32 | 1.8394 | 1.7853 | 2.5996 | 40/40 | 181 |
| 7 | 34 | 1.6807 | 1.6245 | 2.9700 | 40/40 | 172 |
| 8 | 32 | 1.5726 | 1.5213 | 2.2051 | 40/40 | 111 |
| 9 | 34 | 1.5726 | 1.5213 | 1.9550 | 40/40 | 124 |
| 10 | 29 | 1.5604 | 1.5070 | 2.1534 | 40/40 | 109 |
| 11 | 29 | 1.5604 | 1.5070 | 2.6429 | 40/40 | 115 |
| 12 | 30 | 1.5604 | 1.5070 | 1.8830 | 40/40 | 133 |
| 13 | 29 | 1.5392 | 1.4858 | 2.2613 | 40/40 | 133 |
| 14 | 32 | 1.5168 | 1.4657 | 1.8001 | 40/40 | 140 |
| 15 | 35 | 1.5155 | 1.4637 | 2.0053 | 40/40 | 150 |
| 16 | 29 | 1.5155 | 1.4637 | 2.3327 | 40/40 | 137 |
| 17 | 33 | 1.5155 | 1.4637 | 1.7022 | 40/40 | 146 |
| 18 | 31 | 1.5155 | 1.4637 | 1.7413 | 40/40 | 144 |
| 19 | 30 | 1.5155 | 1.4637 | 2.1316 | 40/40 | 141 |
| 20 | 35 | 1.5155 | 1.4637 | 1.8519 | 40/40 | 151 |

## Hiperparametros

| Parametro | Base | Mejor | Rango de busqueda | Nota |
|---|---|---|---|---|
| `orb_nfeatures` | 1500 | **3135** | 200 - 4000 |  |
| `orb_scaleFactor` | 1.2 | **1.5344** | 1.05 - 2 |  |
| `orb_nlevels` | 6 | **9** | 1 - 12 |  |
| `orb_patchSize` | 19 | **49** | 9 - 63 |  |
| `orb_fastThreshold` | 10 | **36** | 3 - 50 |  |
| `lowe_ratio` | 0.75 | **0.5084** | 0.4 - 0.95 |  |
| `disp_min` | 2.0 | **8.253** | 0.5 - 40 |  |
| `pnp_iterations` | 200 | **356** | 50 - 1000 |  |
| `pnp_reproj_err` | 2.0 | **1.6519** | 0.3 - 10 |  |
| `min_pnp_inliers` | 12 | **19** | 6 - 100 |  |
| `floor_band` | 0.35 | **0.2289** | 0.1 - 0.6 |  |
| `floor_ransac_mm` | 40.0 | **18.45** | 5 - 150 |  |

Acoplados: `orb_edgeThreshold` = `orb_patchSize` y `min_pnp_matches` = `min_pnp_inliers`. Un valor pegado al limite sugiere que el optimo puede estar fuera del rango.

## Los 5 mejores

| # | Fitness | ATE (m) | Parametros |
|---|---|---|---|
| 1 | 1.5155 | 1.4637 | orb_nfeatures=3135, orb_scaleFactor=1.5344, orb_nlevels=9, orb_patchSize=49, orb_fastThreshold=36, lowe_ratio=0.5084, disp_min=8.253, pnp_iterations=356, pnp_reproj_err=1.6519, min_pnp_inliers=19, floor_band=0.2289, floor_ransac_mm=18.45 |
| 2 | 1.5155 | 1.4637 | orb_nfeatures=3135, orb_scaleFactor=1.5344, orb_nlevels=9, orb_patchSize=49, orb_fastThreshold=36, lowe_ratio=0.5084, disp_min=8.253, pnp_iterations=356, pnp_reproj_err=1.6519, min_pnp_inliers=19, floor_band=0.2289, floor_ransac_mm=18.4504 |
| 3 | 1.5155 | 1.4637 | orb_nfeatures=3135, orb_scaleFactor=1.5344, orb_nlevels=9, orb_patchSize=49, orb_fastThreshold=36, lowe_ratio=0.5084, disp_min=8.253, pnp_iterations=356, pnp_reproj_err=1.6519, min_pnp_inliers=19, floor_band=0.2289, floor_ransac_mm=18.4498 |
| 4 | 1.5155 | 1.4637 | orb_nfeatures=3135, orb_scaleFactor=1.5344, orb_nlevels=9, orb_patchSize=49, orb_fastThreshold=36, lowe_ratio=0.5084, disp_min=8.253, pnp_iterations=356, pnp_reproj_err=1.6519, min_pnp_inliers=19, floor_band=0.2289, floor_ransac_mm=18.4498 |
| 5 | 1.5155 | 1.4637 | orb_nfeatures=3135, orb_scaleFactor=1.5344, orb_nlevels=9, orb_patchSize=49, orb_fastThreshold=36, lowe_ratio=0.5084, disp_min=8.253, pnp_iterations=356, pnp_reproj_err=1.6519, min_pnp_inliers=19, floor_band=0.2289, floor_ransac_mm=18.491 |

## Archivos

- `best_vo_params.json`: mejor individuo.
- `ga_history.csv`: una fila por generacion.
- `individuos.csv`: todas las evaluaciones, con sus parametros.
