# Algoritmo genético para los hiperparámetros de la odometría

Busca los hiperparámetros de `visual_odometry.py` (ORB, ratio de Lowe, PnP, disparidad
mínima, piso) que dan menos error de trayectoria en KITTI 07, cuya trayectoria real se
conoce.

## Archivos

| Archivo | Qué hace |
|---|---|
| `VO.py` | Puente a `../visual_odometry.py`. Solo define `DEFAULT_VO_PARAMS`, la línea base en escala KITTI |
| `evaluator.py` | Carga KITTI en RAM y calcula el fitness de un juego de parámetros con `evo` |
| `optimize_ga.py` | AG con DEAP (SBX, mutación polinomial, torneo, elitismo) y los rangos originales |
| `correr_ga_presupuesto.py` | Corre el AG dentro de un límite de tiempo y escribe `resultados_<fecha>/` con el reporte |
| `verificacion.py` | Prueba rápida de la calibración y la disparidad de KITTI |
| `07/calib.txt`, `07/times.txt`, `07.txt` | Calibración, tiempos y trayectoria real (ground truth) de KITTI 07 |

## Una sola odometría

El AG evalúa **la misma clase** `VisualOdometry` que usa el carrito. Cada individuo
se pasa como `params={...}`.

Antes `VO.py` era una copia que se fue separando del original: truncaba la disparidad,
no usaba la posición subpíxel ni el filtro de puntos lejanos. Con la copia, la línea
base daba ATE 11.3 m y los "mejores" parámetros 6.7 m. En la odometría real daban
6.1 m y **9.7 m**: el AG había ajustado los parámetros a los errores de la copia. Las
tandas del 15-nov-2026 se borraron por eso (siguen en el historial de git).

Lo único que cambia entre KITTI y el carrito son los valores que dependen de la escala
de la escena: `jump_max_trans`, `jump_max_rot`, `floor_z_max`, `pnp_z_max` y
`floor_ransac_mm`. Los primeros cuatro están fijos en `VO.py`. `floor_ransac_mm` es un
gen, pero no se copia al carrito.

## Datos

No están en el repo (~8 GB):

- Imágenes KITTI 07: https://drive.google.com/drive/u/0/folders/12WzWsZTj7QCItEboCuh9qT6GQHKRqffE
- Disparidades RAFT-Stereo (`*_disp.npy`): https://drive.google.com/drive/u/0/folders/1QanGHPlGLYNFydiuA57dK2G_b8GQMf75

Van en `GA/07/image_2/` y `GA/disparidad/`. También pueden ser enlaces simbólicos,
que `.gitignore` ignora igual:

```bash
ln -s "/ruta/a/Datos evolutivo/image_2" GA/07/image_2
ln -s "/ruta/a/Datos evolutivo/disparidad" GA/disparidad
```

## Uso

```bash
pip install numpy scipy opencv-python-headless deap evo
cd GA
python correr_ga_presupuesto.py --minutos 60 --amplio --todo-el-equipo
```

- `--amplio`: rangos más anchos que los originales de `optimize_ga.py`.
- `--todo-el-equipo`: un worker por hilo lógico. Sin la bandera se usa el 60 % de los hilos.
- En Linux y macOS los workers comparten una sola copia de los frames en RAM (fork).
  En Windows cada worker carga la suya, y la RAM limita cuántos caben.

Fitness = (ATE + RPE_trasl + 0.1 · RPE_rot) / cobertura², en metros y grados. Menor es mejor.

## Resultado actual

`resultados_20261124_213232/`: 60 min, 20 workers, rangos amplios, 672 evaluaciones.
ATE 6.08 m (línea base) → **1.46 m** en los 694.7 m de KITTI 07. Ningún parámetro quedó
en el límite de su rango. Los valores ya están aplicados como constantes en
`visual_odometry.py`, excepto `floor_ransac_mm`, que depende de la escala.

## Limitaciones

- Se optimiza y se evalúa en la misma secuencia (07). Falta probar en otra secuencia
  de KITTI para saber si los parámetros generalizan.
- KITTI es un auto en la calle y el carrito anda en un cuarto con poca textura. Hay que
  validar los parámetros con una sesión del carrito (`reprocesar.py`).
- Los números cambian algo con la versión de OpenCV (el detector ORB y el RANSAC de PnP),
  así que conviene comparar solo corridas hechas en el mismo entorno.
