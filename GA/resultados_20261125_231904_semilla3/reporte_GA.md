# Reporte del algoritmo genetico (2026-11-25 23:53)

## Resultado

| Configuracion | Fitness | ATE (m) | RPE trasl. (m) | RPE rot. (grados) | Cobertura |
|---|---|---|---|---|---|
| linea base (DEFAULT_VO_PARAMS) | 6.1820 | 6.0751 | 0.0851 | 0.2178 | 1.000 |
| **mejor de esta corrida** | **1.4584** | 1.4107 | 0.0279 | 0.1983 | 1.000 |

Todas las filas se evaluaron en esta corrida, con los mismos frames y el mismo codigo, asi que son comparables entre si. Aptitud "estandar": Fitness = (ATE + RPE_trasl + 0.1 * RPE_rot) / cobertura^2, RPE sobre tramos de 1 frame(s); menor es mejor.

- Semilla: 3. Poblacion sembrada con corridas previas: no.

## Tiempo

- Limite pedido: 40 min. Tiempo real total: **35.0 min** (AG: 34.6 min; el resto es medicion y carga).
- Fin: corte por reloj tras la generacion 15: la siguiente (~202 s) no cabia en el limite.
- Evaluaciones: 508 (17 invalidas por cobertura < 50 % o error).

## Calculo del presupuesto

- Equipo: 12th Gen Intel(R) Core(TM) i9-12900H, 20 hilos logicos, RAM libre 30.0 de 38.9 GB.
- Medicion en un solo proceso sobre 120 frames: 23.6 ms/frame con los parametros base y 56.7 ms/frame con el caso pesado (3000 esquinas, 10 niveles, 500 iteraciones de PnP).
- Tiempo planeado por frame en paralelo: 72.2 ms (0.35 base + 0.65 pesado, por 1.6 de perdida al usar todos los nucleos).
- Frames en RAM: 1.40 GB (1.30 MB por frame), una sola copia compartida por todos los workers (fork). Memoria por worker: 0.50 GB. Workers: 20 (CPU permite 20, RAM permite 39).
- Plan elegido: 1101 frames, poblacion 40, 12 generaciones estimadas (se siguen corriendo generaciones mientras quepan en el limite), ~79 s por evaluacion, total estimado 34.9 min de 35.2 planeables (88% del limite).
- Real: generacion 0 en 178 s; las demas en promedio 127 s (estimado 159 s).

| Frames | Poblacion | Generaciones que caben | Total estimado (min) |
|---|---|---|---|
| 1101 | 40 | 12 | 34.9 |
| 1101 | 20 | 25 | 34.9 |
| 800 | 40 | 17 | 35.1 |
| 800 | 20 | 35 | 35.1 |
| 550 | 40 | 25 | 34.7 |
| 550 | 20 | 51 | 34.7 |
| 300 | 40 | 47 | 34.9 |
| 300 | 20 | 95 | 34.9 |

## Configuracion del AG

- Cruce SBX (eta 15, prob. 0.75), mutacion polinomial (eta 20, indpb 0.25, prob. 0.35), torneo de 3, elitismo de 2, semilla 3.
- Secuencias de entrenamiento: KITTI 07.
- Rangos de busqueda: ampliados (--amplio).
- Poblacion inicial sembrada con: linea base (DEFAULT_VO_PARAMS).

## Convergencia

| Gen | Evaluados | Mejor fitness | ATE (m) | Fitness medio | Validos | Tiempo (s) |
|---|---|---|---|---|---|---|
| 0 | 40 | 1.6370 | 1.5899 | 58.9088 | 28/40 | 178 |
| 1 | 33 | 1.6370 | 1.5899 | 25.1266 | 35/40 | 171 |
| 2 | 35 | 1.6370 | 1.5899 | 11.5516 | 39/40 | 198 |
| 3 | 31 | 1.6370 | 1.5899 | 4.2149 | 40/40 | 202 |
| 4 | 32 | 1.5403 | 1.4927 | 2.2419 | 40/40 | 154 |
| 5 | 33 | 1.5403 | 1.4927 | 1.8160 | 40/40 | 116 |
| 6 | 30 | 1.5403 | 1.4927 | 1.7351 | 40/40 | 111 |
| 7 | 34 | 1.5403 | 1.4927 | 1.7202 | 40/40 | 106 |
| 8 | 32 | 1.5403 | 1.4927 | 1.6586 | 40/40 | 106 |
| 9 | 27 | 1.5403 | 1.4927 | 1.6285 | 40/40 | 94 |
| 10 | 34 | 1.5300 | 1.4822 | 1.6370 | 40/40 | 111 |
| 11 | 26 | 1.5300 | 1.4822 | 1.6360 | 40/40 | 108 |
| 12 | 25 | 1.5300 | 1.4822 | 1.5891 | 40/40 | 88 |
| 13 | 29 | 1.4756 | 1.4277 | 1.6303 | 40/40 | 100 |
| 14 | 38 | 1.4711 | 1.4233 | 1.6280 | 40/40 | 123 |
| 15 | 29 | 1.4584 | 1.4107 | 1.5486 | 40/40 | 110 |

## Hiperparametros

| Parametro | Base | Mejor | Rango de busqueda | Nota |
|---|---|---|---|---|
| `orb_nfeatures` | 1500 | **3780** | 200 - 4000 |  |
| `orb_scaleFactor` | 1.2 | **1.7091** | 1.05 - 2 |  |
| `orb_nlevels` | 6 | **11** | 1 - 12 |  |
| `orb_patchSize` | 19 | **58** | 9 - 63 |  |
| `orb_fastThreshold` | 10 | **45** | 3 - 50 |  |
| `lowe_ratio` | 0.75 | **0.7002** | 0.4 - 0.95 |  |
| `disp_min` | 2.0 | **0.873** | 0.5 - 40 | en el limite inferior |
| `pnp_iterations` | 200 | **758** | 50 - 1000 |  |
| `pnp_reproj_err` | 2.0 | **1.9288** | 0.3 - 10 |  |
| `min_pnp_inliers` | 12 | **34** | 6 - 100 |  |
| `floor_band` | 0.35 | **0.4315** | 0.1 - 0.6 |  |
| `floor_ransac_mm` | 40.0 | **81.1198** | 5 - 150 |  |

Acoplados: `orb_edgeThreshold` = `orb_patchSize` y `min_pnp_matches` = `min_pnp_inliers`. Un valor pegado al limite sugiere que el optimo puede estar fuera del rango.

## Los 5 mejores

| # | Fitness | ATE (m) | Parametros |
|---|---|---|---|
| 1 | 1.4584 | 1.4107 | orb_nfeatures=3780, orb_scaleFactor=1.7091, orb_nlevels=11, orb_patchSize=58, orb_fastThreshold=45, lowe_ratio=0.7002, disp_min=0.873, pnp_iterations=758, pnp_reproj_err=1.9288, min_pnp_inliers=34, floor_band=0.4315, floor_ransac_mm=81.1198 |
| 2 | 1.4584 | 1.4107 | orb_nfeatures=3780, orb_scaleFactor=1.7091, orb_nlevels=11, orb_patchSize=58, orb_fastThreshold=45, lowe_ratio=0.7002, disp_min=0.873, pnp_iterations=758, pnp_reproj_err=1.9288, min_pnp_inliers=33, floor_band=0.4315, floor_ransac_mm=81.1198 |
| 3 | 1.4711 | 1.4233 | orb_nfeatures=3778, orb_scaleFactor=1.7091, orb_nlevels=11, orb_patchSize=58, orb_fastThreshold=45, lowe_ratio=0.7002, disp_min=0.873, pnp_iterations=758, pnp_reproj_err=1.9288, min_pnp_inliers=34, floor_band=0.4315, floor_ransac_mm=81.1198 |
| 4 | 1.4711 | 1.4233 | orb_nfeatures=3779, orb_scaleFactor=1.7091, orb_nlevels=11, orb_patchSize=58, orb_fastThreshold=45, lowe_ratio=0.7002, disp_min=0.873, pnp_iterations=758, pnp_reproj_err=1.9288, min_pnp_inliers=34, floor_band=0.4315, floor_ransac_mm=81.1198 |
| 5 | 1.4711 | 1.4233 | orb_nfeatures=3779, orb_scaleFactor=1.7091, orb_nlevels=11, orb_patchSize=58, orb_fastThreshold=45, lowe_ratio=0.7002, disp_min=0.873, pnp_iterations=758, pnp_reproj_err=1.9288, min_pnp_inliers=34, floor_band=0.4315, floor_ransac_mm=81.1198 |

## Archivos

- `best_vo_params.json`: mejor individuo.
- `ga_history.csv`: una fila por generacion.
- `individuos.csv`: todas las evaluaciones, con sus parametros.
