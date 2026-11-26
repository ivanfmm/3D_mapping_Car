# Corridas del AG del 25-nov-2026: semillas y aptitud con curvas

Generado por `analisis/analizar_semillas.py`. Todas las métricas se calcularon de nuevo aquí, con el mismo código y los mismos datos.

## 1. Corridas

| Corrida | Carpeta | Generaciones | Fitness de entrenamiento |
|---|---|---|---|
| semilla 1 | `GA/resultados_20261125_220933_semilla1/` | 12 | 1.5756 |
| semilla 2 | `GA/resultados_20261125_224431_semilla2/` | 12 | 1.4698 |
| semilla 3 | `GA/resultados_20261125_231904_semilla3/` | 15 | 1.4584 |
| semilla 4 | `GA/resultados_20261125_235406_semilla4/` | 14 | 1.6701 |
| aptitud curvas | `GA/resultados_20261126_002932_curvas/` | 17 | 2.4536 |
| entrenado 07+06 | `GA/resultados_20261126_010853_multi0706/` | 6 | 4.1532 |
| unificado 24-nov | `GA/resultados_20261124_213232/` | 20 | 1.5155 |

El fitness de "aptitud curvas" no es comparable con los demás (otra fórmula); por eso todas las corridas se comparan abajo con las mismas métricas.

## 2. Variabilidad del mejor cromosoma entre semillas

Semillas: semilla 1, semilla 2, semilla 3, semilla 4. *Rango normalizado* = diferencia entre el valor máximo y el mínimo de las semillas, como fracción del rango de búsqueda (0 = todas iguales, 1 = de un extremo al otro).

| Gen | semilla 1 | semilla 2 | semilla 3 | semilla 4 | Media | Desv. est. | Rango normalizado |
|---|---|---|---|---|---|---|---|
| `orb_nfeatures` | 2724 | 3943 | 3780 | 3032 | 3.37e+03 | 585 | 0.32 |
| `orb_scaleFactor` | 1.5674 | 1.6551 | 1.7091 | 1.6426 | 1.64 | 0.0584 | 0.15 |
| `orb_nlevels` | 3 | 8 | 11 | 11 | 8.25 | 3.77 | 0.73 |
| `orb_patchSize` | 62 | 53 | 58 | 58 | 57.8 | 3.69 | 0.17 |
| `orb_fastThreshold` | 40 | 47 | 45 | 36 | 42 | 4.97 | 0.23 |
| `lowe_ratio` | 0.6841 | 0.4422 | 0.7002 | 0.5053 | 0.583 | 0.129 | 0.47 |
| `disp_min` | 9.3162 | 7.474 | 0.873 | 4.3409 | 5.5 | 3.71 | 0.21 |
| `pnp_iterations` | 670 | 73 | 758 | 80 | 395 | 370 | 0.72 |
| `pnp_reproj_err` | 4.1305 | 2.6879 | 1.9288 | 3.3399 | 3.02 | 0.937 | 0.23 |
| `min_pnp_inliers` | 60 | 31 | 34 | 10 | 33.8 | 20.5 | 0.53 |
| `floor_band` | 0.2606 | 0.1008 | 0.4315 | 0.3087 | 0.275 | 0.137 | 0.66 |
| `floor_ransac_mm` | 97.4753 | 86.1868 | 81.1198 | 146.368 | 103 | 29.8 | 0.45 |

## 3. Mismas métricas para todas las configuraciones

### KITTI: 07 (entrenamiento de todas), 06 (validación; también entrenamiento de "entrenado 07+06") y 09 (prueba: nadie la usa para entrenar)

| Configuración | ATE 07 (m) | ATE 06 (m) | ATE 09 (m) | RPE trasl. 09 (m) | Cobertura 09 | ATE 06 vs. Chris | ATE 09 vs. Chris |
|---|---|---|---|---|---|---|---|
| config. de Chris | 4.117 | 13.155 | 18.781 | 0.0592 | 1.000 | — | — |
| semilla 1 | 1.500 | 59.540 | 58.585 | 0.8183 | 0.947 | +352.6 % | +211.9 % |
| semilla 2 | 1.420 | 93.758 | 88.875 | 1.0839 | 0.904 | +612.7 % | +373.2 % |
| semilla 3 | 1.411 | 8.419 | 12.196 | 0.0466 | 1.000 | -36.0 % | -35.1 % |
| semilla 4 | 1.617 | 8.550 | 12.040 | 0.0611 | 1.000 | -35.0 % | -35.9 % |
| aptitud curvas | 1.439 | 39.623 | 82.193 | 0.6995 | 0.957 | +201.2 % | +337.6 % |
| entrenado 07+06 | 1.975 | 6.211 | 19.423 | 0.3125 | 0.992 | -52.8 % | +3.4 % |
| unificado 24-nov | 1.464 | 16.408 | 46.234 | 0.5705 | 0.975 | +24.7 % | +146.2 % |

### Carrito: ida y vuelta (`session_20261125_201349`)

| Configuración | Frames con pose | Recorrido (m) | Punto más lejano (m) | Distancia final (m) | Giro neto (°) |
|---|---|---|---|---|---|
| config. de Chris | 98.7 % | 2.46 | 1.16 | 0.86 | +117 |
| semilla 1 | 53.6 % | 0.90 | 0.81 | 0.81 | -13 |
| semilla 2 | 56.4 % | 0.76 | 0.61 | 0.61 | -20 |
| semilla 3 | 57.4 % | 0.95 | 0.77 | 0.77 | -24 |
| semilla 4 | 88.8 % | 2.32 | 1.33 | 1.33 | +54 |
| aptitud curvas | 22.2 % | 0.02 | 0.00 | 0.00 | -0 |
| entrenado 07+06 | 79.8 % | 2.12 | 1.58 | 1.58 | +2 |
| unificado 24-nov | 78.8 % | 1.80 | 1.38 | 1.38 | -6 |

### Carrito: recta (`session_20261125_203532`)

| Configuración | Frames con pose | Recorrido (m) | Punto más lejano (m) | Distancia final (m) | Giro neto (°) |
|---|---|---|---|---|---|
| config. de Chris | 100.0 % | 4.68 | 4.60 | 4.60 | +5 |
| semilla 1 | 30.2 % | 0.97 | 0.89 | 0.89 | +1 |
| semilla 2 | 36.8 % | 1.32 | 1.22 | 1.22 | +0 |
| semilla 3 | 39.3 % | 1.54 | 1.46 | 1.46 | +1 |
| semilla 4 | 84.1 % | 3.50 | 3.36 | 3.36 | +3 |
| aptitud curvas | 17.3 % | 0.13 | 0.10 | 0.10 | -0 |
| entrenado 07+06 | 78.0 % | 3.59 | 3.02 | 2.99 | -5 |
| unificado 24-nov | 65.1 % | 2.29 | 2.21 | 2.21 | +4 |

## 4. Ganador por generalización (menor ATE en KITTI 09): **semilla 4**

