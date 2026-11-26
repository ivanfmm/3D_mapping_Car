# Reporte del algoritmo genetico (2026-11-26 01:08)

## Resultado

| Configuracion | Fitness | ATE (m) | RPE trasl. (m) | RPE rot. (grados) | Cobertura |
|---|---|---|---|---|---|
| linea base (DEFAULT_VO_PARAMS) | 7.3656 | 6.0751 | 0.4163 | 0.8741 | 1.000 |
| **mejor de esta corrida** | **2.4536** | 1.4390 | 0.1882 | 0.8264 | 1.000 |

Todas las filas se evaluaron en esta corrida, con los mismos frames y el mismo codigo, asi que son comparables entre si. Aptitud "curvas": Fitness = (ATE + RPE_trasl + 1 * RPE_rot) / cobertura^2, RPE sobre tramos de 10 frame(s); menor es mejor.

- Semilla: 1. Poblacion sembrada con corridas previas: no.

## Tiempo

- Limite pedido: 45 min. Tiempo real total: **39.2 min** (AG: 38.8 min; el resto es medicion y carga).
- Fin: corte por reloj tras la generacion 17: la siguiente (~219 s) no cabia en el limite.
- Evaluaciones: 547 (15 invalidas por cobertura < 50 % o error).

## Calculo del presupuesto

- Equipo: 12th Gen Intel(R) Core(TM) i9-12900H, 20 hilos logicos, RAM libre 30.9 de 38.9 GB.
- Medicion en un solo proceso sobre 120 frames: 19.3 ms/frame con los parametros base y 45.3 ms/frame con el caso pesado (3000 esquinas, 10 niveles, 500 iteraciones de PnP).
- Tiempo planeado por frame en paralelo: 57.9 ms (0.35 base + 0.65 pesado, por 1.6 de perdida al usar todos los nucleos).
- Frames en RAM: 1.40 GB (1.30 MB por frame), una sola copia compartida por todos los workers (fork). Memoria por worker: 0.50 GB. Workers: 20 (CPU permite 20, RAM permite 41).
- Plan elegido: 1101 frames, poblacion 40, 17 generaciones estimadas (se siguen corriendo generaciones mientras quepan en el limite), ~64 s por evaluacion, total estimado 38.7 min de 39.6 planeables (88% del limite).
- Real: generacion 0 en 223 s; las demas en promedio 124 s (estimado 127 s).

| Frames | Poblacion | Generaciones que caben | Total estimado (min) |
|---|---|---|---|
| 1101 | 40 | 17 | 38.7 |
| 1101 | 20 | 35 | 38.7 |
| 800 | 40 | 24 | 39.0 |
| 800 | 20 | 49 | 39.0 |
| 550 | 40 | 36 | 39.6 |
| 550 | 20 | 73 | 39.6 |
| 300 | 40 | 66 | 39.0 |
| 300 | 20 | 134 | 39.3 |

## Configuracion del AG

- Cruce SBX (eta 15, prob. 0.75), mutacion polinomial (eta 20, indpb 0.25, prob. 0.35), torneo de 3, elitismo de 2, semilla 1.
- Secuencias de entrenamiento: KITTI 07.
- Rangos de busqueda: ampliados (--amplio).
- Poblacion inicial sembrada con: linea base (DEFAULT_VO_PARAMS).

## Convergencia

| Gen | Evaluados | Mejor fitness | ATE (m) | Fitness medio | Validos | Tiempo (s) |
|---|---|---|---|---|---|---|
| 0 | 40 | 2.8406 | 1.6866 | 73.7429 | 28/40 | 223 |
| 1 | 28 | 2.8406 | 1.6866 | 30.4836 | 36/40 | 153 |
| 2 | 32 | 2.8406 | 1.6866 | 9.5648 | 40/40 | 164 |
| 3 | 28 | 2.8341 | 1.6862 | 4.6399 | 40/40 | 152 |
| 4 | 35 | 2.6806 | 1.5343 | 4.0629 | 40/40 | 219 |
| 5 | 29 | 2.6806 | 1.5343 | 3.9365 | 40/40 | 122 |
| 6 | 31 | 2.5991 | 1.5809 | 3.1964 | 40/40 | 128 |
| 7 | 30 | 2.5991 | 1.5809 | 3.4926 | 40/40 | 125 |
| 8 | 31 | 2.5987 | 1.5808 | 3.3819 | 40/40 | 118 |
| 9 | 27 | 2.5987 | 1.5808 | 3.4816 | 40/40 | 111 |
| 10 | 31 | 2.5689 | 1.5446 | 3.3531 | 40/40 | 117 |
| 11 | 31 | 2.5345 | 1.5117 | 5.1657 | 40/40 | 120 |
| 12 | 27 | 2.5345 | 1.5117 | 3.7383 | 40/40 | 89 |
| 13 | 30 | 2.5329 | 1.5125 | 3.7290 | 40/40 | 103 |
| 14 | 25 | 2.4595 | 1.4401 | 5.7009 | 40/40 | 87 |
| 15 | 32 | 2.4576 | 1.4398 | 3.8052 | 40/40 | 101 |
| 16 | 27 | 2.4576 | 1.4398 | 2.5979 | 40/40 | 91 |
| 17 | 33 | 2.4536 | 1.4390 | 3.2263 | 40/40 | 106 |

## Hiperparametros

| Parametro | Base | Mejor | Rango de busqueda | Nota |
|---|---|---|---|---|
| `orb_nfeatures` | 1500 | **2850** | 200 - 4000 |  |
| `orb_scaleFactor` | 1.2 | **1.6423** | 1.05 - 2 |  |
| `orb_nlevels` | 6 | **3** | 1 - 12 |  |
| `orb_patchSize` | 19 | **60** | 9 - 63 |  |
| `orb_fastThreshold` | 10 | **48** | 3 - 50 |  |
| `lowe_ratio` | 0.75 | **0.6841** | 0.4 - 0.95 |  |
| `disp_min` | 2.0 | **5.8398** | 0.5 - 40 |  |
| `pnp_iterations` | 200 | **732** | 50 - 1000 |  |
| `pnp_reproj_err` | 2.0 | **1.1653** | 0.3 - 10 |  |
| `min_pnp_inliers` | 12 | **60** | 6 - 100 |  |
| `floor_band` | 0.35 | **0.3801** | 0.1 - 0.6 |  |
| `floor_ransac_mm` | 40.0 | **127.5364** | 5 - 150 |  |

Acoplados: `orb_edgeThreshold` = `orb_patchSize` y `min_pnp_matches` = `min_pnp_inliers`. Un valor pegado al limite sugiere que el optimo puede estar fuera del rango.

## Los 5 mejores

| # | Fitness | ATE (m) | Parametros |
|---|---|---|---|
| 1 | 2.4536 | 1.4390 | orb_nfeatures=2850, orb_scaleFactor=1.6423, orb_nlevels=3, orb_patchSize=60, orb_fastThreshold=48, lowe_ratio=0.6841, disp_min=5.8398, pnp_iterations=732, pnp_reproj_err=1.1653, min_pnp_inliers=60, floor_band=0.3801, floor_ransac_mm=127.5364 |
| 2 | 2.4576 | 1.4398 | orb_nfeatures=2850, orb_scaleFactor=1.6423, orb_nlevels=3, orb_patchSize=60, orb_fastThreshold=48, lowe_ratio=0.6841, disp_min=5.8398, pnp_iterations=635, pnp_reproj_err=1.1653, min_pnp_inliers=59, floor_band=0.3686, floor_ransac_mm=120.3226 |
| 3 | 2.4576 | 1.4398 | orb_nfeatures=2850, orb_scaleFactor=1.6423, orb_nlevels=3, orb_patchSize=60, orb_fastThreshold=48, lowe_ratio=0.6841, disp_min=5.8398, pnp_iterations=735, pnp_reproj_err=1.1653, min_pnp_inliers=60, floor_band=0.3686, floor_ransac_mm=120.4671 |
| 4 | 2.4576 | 1.4398 | orb_nfeatures=2850, orb_scaleFactor=1.6423, orb_nlevels=3, orb_patchSize=60, orb_fastThreshold=48, lowe_ratio=0.6841, disp_min=5.8398, pnp_iterations=731, pnp_reproj_err=1.1653, min_pnp_inliers=59, floor_band=0.3686, floor_ransac_mm=120.3226 |
| 5 | 2.4576 | 1.4398 | orb_nfeatures=2850, orb_scaleFactor=1.6423, orb_nlevels=3, orb_patchSize=60, orb_fastThreshold=48, lowe_ratio=0.6841, disp_min=5.8398, pnp_iterations=731, pnp_reproj_err=1.1653, min_pnp_inliers=59, floor_band=0.3686, floor_ransac_mm=120.3226 |

## Archivos

- `best_vo_params.json`: mejor individuo.
- `ga_history.csv`: una fila por generacion.
- `individuos.csv`: todas las evaluaciones, con sus parametros.
