# Reporte del algoritmo genetico (2026-11-26 01:57)

## Resultado

| Configuracion | Fitness | ATE (m) | RPE trasl. (m) | RPE rot. (grados) | Cobertura |
|---|---|---|---|---|---|
| linea base (DEFAULT_VO_PARAMS) | 9.4227 | 9.3172 | 0.0876 | 0.1792 | 1.000 |
| **mejor de esta corrida** | **4.1532** | 4.0931 | 0.0467 | 0.1336 | 1.000 |

Todas las filas se evaluaron en esta corrida, con los mismos frames y el mismo codigo, asi que son comparables entre si. Aptitud "estandar": Fitness = (ATE + RPE_trasl + 0.1 * RPE_rot) / cobertura^2, RPE sobre tramos de 1 frame(s); menor es mejor.

- Semilla: 1. Poblacion sembrada con corridas previas: no.

## Tiempo

- Limite pedido: 60 min. Tiempo real total: **48.7 min** (AG: 48.1 min; el resto es medicion y carga).
- Fin: corte por reloj tras la generacion 6: la siguiente (~492 s) no cabia en el limite.
- Evaluaciones: 236 (30 invalidas por cobertura < 50 % o error).

## Calculo del presupuesto

- Equipo: 12th Gen Intel(R) Core(TM) i9-12900H, 20 hilos logicos, RAM libre 30.9 de 38.9 GB.
- Medicion en un solo proceso sobre 120 frames: 20.5 ms/frame con los parametros base y 48.5 ms/frame con el caso pesado (3000 esquinas, 10 niveles, 500 iteraciones de PnP).
- Tiempo planeado por frame en paralelo: 61.9 ms (0.35 base + 0.65 pesado, por 1.6 de perdida al usar todos los nucleos).
- Frames en RAM: 2.79 GB (1.30 MB por frame), una sola copia compartida por todos los workers (fork). Memoria por worker: 0.50 GB. Workers: 20 (CPU permite 20, RAM permite 39).
- Plan elegido: 2202 frames, poblacion 40, 10 generaciones estimadas (se siguen corriendo generaciones mientras quepan en el limite), ~136 s por evaluacion, total estimado 50.7 min de 52.8 planeables (88% del limite).
- Real: generacion 0 en 406 s; las demas en promedio 414 s (estimado 273 s).

| Frames | Poblacion | Generaciones que caben | Total estimado (min) |
|---|---|---|---|
| 2202 | 40 | 10 | 50.7 |
| 2202 | 20 | 21 | 50.7 |

## Configuracion del AG

- Cruce SBX (eta 15, prob. 0.75), mutacion polinomial (eta 20, indpb 0.25, prob. 0.35), torneo de 3, elitismo de 2, semilla 1.
- Secuencias de entrenamiento: KITTI 07, 06 (aptitud = promedio de las secuencias).
- Rangos de busqueda: ampliados (--amplio).
- Poblacion inicial sembrada con: linea base (DEFAULT_VO_PARAMS).

## Convergencia

| Gen | Evaluados | Mejor fitness | ATE (m) | Fitness medio | Validos | Tiempo (s) |
|---|---|---|---|---|---|---|
| 0 | 40 | 6.6727 | 6.5713 | 86.0529 | 18/40 | 406 |
| 1 | 34 | 4.9246 | 4.8588 | 55.6920 | 32/40 | 389 |
| 2 | 34 | 4.9246 | 4.8588 | 15.9920 | 39/40 | 373 |
| 3 | 32 | 4.4591 | 4.4009 | 9.9317 | 40/40 | 412 |
| 4 | 32 | 4.4591 | 4.4009 | 5.3439 | 40/40 | 407 |
| 5 | 28 | 4.1532 | 4.0931 | 4.8832 | 40/40 | 409 |
| 6 | 36 | 4.1532 | 4.0931 | 4.7956 | 40/40 | 492 |

## Hiperparametros

| Parametro | Base | Mejor | Rango de busqueda | Nota |
|---|---|---|---|---|
| `orb_nfeatures` | 1500 | **3892** | 200 - 4000 | en el limite superior |
| `orb_scaleFactor` | 1.2 | **1.2135** | 1.05 - 2 |  |
| `orb_nlevels` | 6 | **6** | 1 - 12 |  |
| `orb_patchSize` | 19 | **62** | 9 - 63 | en el limite superior |
| `orb_fastThreshold` | 10 | **46** | 3 - 50 |  |
| `lowe_ratio` | 0.75 | **0.5807** | 0.4 - 0.95 |  |
| `disp_min` | 2.0 | **6.8035** | 0.5 - 40 |  |
| `pnp_iterations` | 200 | **558** | 50 - 1000 |  |
| `pnp_reproj_err` | 2.0 | **1.8319** | 0.3 - 10 |  |
| `min_pnp_inliers` | 12 | **10** | 6 - 100 |  |
| `floor_band` | 0.35 | **0.5672** | 0.1 - 0.6 |  |
| `floor_ransac_mm` | 40.0 | **26.3185** | 5 - 150 |  |

Acoplados: `orb_edgeThreshold` = `orb_patchSize` y `min_pnp_matches` = `min_pnp_inliers`. Un valor pegado al limite sugiere que el optimo puede estar fuera del rango.

## Los 5 mejores

| # | Fitness | ATE (m) | Parametros |
|---|---|---|---|
| 1 | 4.1532 | 4.0931 | orb_nfeatures=3892, orb_scaleFactor=1.2135, orb_nlevels=6, orb_patchSize=62, orb_fastThreshold=46, lowe_ratio=0.5807, disp_min=6.8035, pnp_iterations=558, pnp_reproj_err=1.8319, min_pnp_inliers=10, floor_band=0.5672, floor_ransac_mm=26.3185 |
| 2 | 4.2178 | 4.1574 | orb_nfeatures=3809, orb_scaleFactor=1.1295, orb_nlevels=6, orb_patchSize=63, orb_fastThreshold=48, lowe_ratio=0.5809, disp_min=4.7091, pnp_iterations=539, pnp_reproj_err=1.2621, min_pnp_inliers=10, floor_band=0.5637, floor_ransac_mm=26.3185 |
| 3 | 4.4413 | 4.3842 | orb_nfeatures=3819, orb_scaleFactor=1.1814, orb_nlevels=2, orb_patchSize=62, orb_fastThreshold=46, lowe_ratio=0.8699, disp_min=5.0029, pnp_iterations=539, pnp_reproj_err=0.7777, min_pnp_inliers=6, floor_band=0.5472, floor_ransac_mm=117.4524 |
| 4 | 4.4509 | 4.3963 | orb_nfeatures=3820, orb_scaleFactor=1.2933, orb_nlevels=4, orb_patchSize=62, orb_fastThreshold=40, lowe_ratio=0.8225, disp_min=4.2023, pnp_iterations=557, pnp_reproj_err=1.6878, min_pnp_inliers=8, floor_band=0.5475, floor_ransac_mm=26.3185 |
| 5 | 4.4528 | 4.3956 | orb_nfeatures=3819, orb_scaleFactor=1.1814, orb_nlevels=2, orb_patchSize=62, orb_fastThreshold=46, lowe_ratio=0.8699, disp_min=5.0029, pnp_iterations=539, pnp_reproj_err=0.7777, min_pnp_inliers=6, floor_band=0.5472, floor_ransac_mm=127.927 |

## Archivos

- `best_vo_params.json`: mejor individuo.
- `ga_history.csv`: una fila por generacion.
- `individuos.csv`: todas las evaluaciones, con sus parametros.
