# Diagnóstico: por qué el AG del 24-nov sobreajusta a KITTI 07

Generado por `analisis/diagnostico_overfitting.py`. Configuración de Chris contra el AG unificado del 24-nov (`GA/resultados_20261124_213232`), frame por frame, en KITTI 07 (entrenamiento) y 06 (validación). Un *salto* es un paso con más de 0.5 m de error de traslación contra la trayectoria real.

| | Chris 07 | AG 07 | Chris 06 | AG 06 |
|---|---|---|---|---|
| Esquinas ORB por frame (mediana) | 1000 | 2191 | 1000 | 2141 |
| Inliers de PnP (mediana) | 331 | 254 | 215 | 88 |
| Frames fallidos (sin pose) | 0 | 0 | 0 | 40 |
| Saltos (> 0.5 m en un paso) | 4 | 0 | 3 | 0 |
| Error por paso, mediana (m) | 0.021 | 0.023 | 0.058 | 0.048 |
| Error por paso, percentil 99 (m) | 0.102 | 0.086 | 0.300 | 0.192 |
| Inliers en los saltos (mediana) | 230 | – | 153 | – |
| Error acumulado en los saltos (m) | 4.8 | 0.0 | 1.6 | 0.0 |
| Error acumulado total (m) | 33.7 | 28.9 | 82.9 | 60.3 |

| Imágenes | KITTI 07 | KITTI 06 |
|---|---|---|
| Brillo medio (mediana) | 93.1 | 91.7 |
| Textura (varianza del Laplaciano, mediana) | 667 | 493 |

En la 06, los frames donde el AG falla o salta tienen textura mediana 560, contra 490 en el resto.

