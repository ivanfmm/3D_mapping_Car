# Reporte del algoritmo genetico (2026-11-25 22:44)

## Resultado

| Configuracion | Fitness | ATE (m) | RPE trasl. (m) | RPE rot. (grados) | Cobertura |
|---|---|---|---|---|---|
| linea base (DEFAULT_VO_PARAMS) | 6.1820 | 6.0751 | 0.0851 | 0.2178 | 1.000 |
| **mejor de esta corrida** | **1.5756** | 1.5003 | 0.0535 | 0.2176 | 1.000 |

Todas las filas se evaluaron en esta corrida, con los mismos frames y el mismo codigo, asi que son comparables entre si. Aptitud "estandar": Fitness = (ATE + RPE_trasl + 0.1 * RPE_rot) / cobertura^2, RPE sobre tramos de 1 frame(s); menor es mejor.

- Semilla: 1. Poblacion sembrada con corridas previas: no.

## Tiempo

- Limite pedido: 40 min. Tiempo real total: **35.0 min** (AG: 34.6 min; el resto es medicion y carga).
- Fin: corte por reloj tras la generacion 12: la siguiente (~232 s) no cabia en el limite.
- Evaluaciones: 422 (15 invalidas por cobertura < 50 % o error).

## Calculo del presupuesto

- Equipo: 12th Gen Intel(R) Core(TM) i9-12900H, 20 hilos logicos, RAM libre 31.0 de 38.9 GB.
- Medicion en un solo proceso sobre 120 frames: 21.3 ms/frame con los parametros base y 50.8 ms/frame con el caso pesado (3000 esquinas, 10 niveles, 500 iteraciones de PnP).
- Tiempo planeado por frame en paralelo: 64.8 ms (0.35 base + 0.65 pesado, por 1.6 de perdida al usar todos los nucleos).
- Frames en RAM: 1.40 GB (1.30 MB por frame), una sola copia compartida por todos los workers (fork). Memoria por worker: 0.50 GB. Workers: 20 (CPU permite 20, RAM permite 41).
- Plan elegido: 1101 frames, poblacion 40, 13 generaciones estimadas (se siguen corriendo generaciones mientras quepan en el limite), ~71 s por evaluacion, total estimado 33.7 min de 35.2 planeables (88% del limite).
- Real: generacion 0 en 234 s; las demas en promedio 153 s (estimado 143 s).

| Frames | Poblacion | Generaciones que caben | Total estimado (min) |
|---|---|---|---|
| 1101 | 40 | 13 | 33.7 |
| 1101 | 20 | 28 | 34.9 |
| 800 | 40 | 19 | 34.9 |
| 800 | 20 | 39 | 34.9 |
| 550 | 40 | 28 | 34.8 |
| 550 | 20 | 57 | 34.8 |
| 300 | 40 | 52 | 34.6 |
| 300 | 20 | 106 | 34.9 |

## Configuracion del AG

- Cruce SBX (eta 15, prob. 0.75), mutacion polinomial (eta 20, indpb 0.25, prob. 0.35), torneo de 3, elitismo de 2, semilla 1.
- Rangos de busqueda: ampliados (--amplio).
- Poblacion inicial sembrada con: linea base (DEFAULT_VO_PARAMS).

## Convergencia

| Gen | Evaluados | Mejor fitness | ATE (m) | Fitness medio | Validos | Tiempo (s) |
|---|---|---|---|---|---|---|
| 0 | 40 | 1.7625 | 1.6866 | 59.2113 | 28/40 | 234 |
| 1 | 28 | 1.7625 | 1.6866 | 25.6967 | 36/40 | 161 |
| 2 | 32 | 1.7625 | 1.6866 | 8.1071 | 40/40 | 169 |
| 3 | 28 | 1.7619 | 1.6862 | 3.7298 | 40/40 | 157 |
| 4 | 35 | 1.6100 | 1.5343 | 3.0903 | 40/40 | 232 |
| 5 | 34 | 1.6027 | 1.5277 | 3.0433 | 40/40 | 168 |
| 6 | 33 | 1.5765 | 1.5016 | 2.2293 | 40/40 | 143 |
| 7 | 31 | 1.5765 | 1.5016 | 3.1010 | 40/40 | 132 |
| 8 | 31 | 1.5765 | 1.5016 | 3.2433 | 40/40 | 130 |
| 9 | 31 | 1.5765 | 1.5016 | 2.3544 | 40/40 | 135 |
| 10 | 37 | 1.5756 | 1.5003 | 2.3280 | 40/40 | 149 |
| 11 | 34 | 1.5756 | 1.5003 | 2.8669 | 40/40 | 139 |
| 12 | 28 | 1.5756 | 1.5003 | 2.7381 | 40/40 | 127 |

## Hiperparametros

| Parametro | Base | Mejor | Rango de busqueda | Nota |
|---|---|---|---|---|
| `orb_nfeatures` | 1500 | **2724** | 200 - 4000 |  |
| `orb_scaleFactor` | 1.2 | **1.5674** | 1.05 - 2 |  |
| `orb_nlevels` | 6 | **3** | 1 - 12 |  |
| `orb_patchSize` | 19 | **62** | 9 - 63 | en el limite superior |
| `orb_fastThreshold` | 10 | **40** | 3 - 50 |  |
| `lowe_ratio` | 0.75 | **0.6841** | 0.4 - 0.95 |  |
| `disp_min` | 2.0 | **9.3162** | 0.5 - 40 |  |
| `pnp_iterations` | 200 | **670** | 50 - 1000 |  |
| `pnp_reproj_err` | 2.0 | **4.1305** | 0.3 - 10 |  |
| `min_pnp_inliers` | 12 | **60** | 6 - 100 |  |
| `floor_band` | 0.35 | **0.2606** | 0.1 - 0.6 |  |
| `floor_ransac_mm` | 40.0 | **97.4753** | 5 - 150 |  |

Acoplados: `orb_edgeThreshold` = `orb_patchSize` y `min_pnp_matches` = `min_pnp_inliers`. Un valor pegado al limite sugiere que el optimo puede estar fuera del rango.

## Los 5 mejores

| # | Fitness | ATE (m) | Parametros |
|---|---|---|---|
| 1 | 1.5756 | 1.5003 | orb_nfeatures=2724, orb_scaleFactor=1.5674, orb_nlevels=3, orb_patchSize=62, orb_fastThreshold=40, lowe_ratio=0.6841, disp_min=9.3162, pnp_iterations=670, pnp_reproj_err=4.1305, min_pnp_inliers=60, floor_band=0.2606, floor_ransac_mm=97.4753 |
| 2 | 1.5756 | 1.5003 | orb_nfeatures=2724, orb_scaleFactor=1.5674, orb_nlevels=3, orb_patchSize=62, orb_fastThreshold=40, lowe_ratio=0.6841, disp_min=9.3162, pnp_iterations=666, pnp_reproj_err=4.1305, min_pnp_inliers=64, floor_band=0.2606, floor_ransac_mm=97.1093 |
| 3 | 1.5756 | 1.5003 | orb_nfeatures=2724, orb_scaleFactor=1.5674, orb_nlevels=3, orb_patchSize=62, orb_fastThreshold=40, lowe_ratio=0.6841, disp_min=9.3162, pnp_iterations=666, pnp_reproj_err=4.1305, min_pnp_inliers=64, floor_band=0.2606, floor_ransac_mm=97.1093 |
| 4 | 1.5756 | 1.5003 | orb_nfeatures=2724, orb_scaleFactor=1.5674, orb_nlevels=3, orb_patchSize=62, orb_fastThreshold=40, lowe_ratio=0.6841, disp_min=9.3162, pnp_iterations=670, pnp_reproj_err=4.1305, min_pnp_inliers=60, floor_band=0.2606, floor_ransac_mm=97.4753 |
| 5 | 1.5756 | 1.5003 | orb_nfeatures=2724, orb_scaleFactor=1.5674, orb_nlevels=3, orb_patchSize=62, orb_fastThreshold=40, lowe_ratio=0.6841, disp_min=9.3162, pnp_iterations=666, pnp_reproj_err=4.1305, min_pnp_inliers=64, floor_band=0.2606, floor_ransac_mm=97.1093 |

## Archivos

- `best_vo_params.json`: mejor individuo.
- `ga_history.csv`: una fila por generacion.
- `individuos.csv`: todas las evaluaciones, con sus parametros.
