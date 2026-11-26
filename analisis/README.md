# Análisis: AG contra parámetros iniciales

Compara la odometría con los parámetros **iniciales** del carrito (antes del AG) contra los
que encontró el **algoritmo genético**, en KITTI 07 y en sesiones reales del carrito.

| Juego de parámetros | De dónde sale |
|---|---|
| **Iniciales** | Commit `b049107`, el último antes de integrar el AG. En el código: `PERFIL_INICIALES` en `visual_odometry.py` |
| **AG en GitHub** | Commit `ff52825`: tandas del 15-nov, optimizadas sobre la copia vieja `GA/VO.py` |
| **AG unificado** | Commit `7ece09a`: corrida de 60 min sobre `visual_odometry.py` (`GA/resultados_20261124_213232/`) |

## Valores

| Parámetro | Iniciales | AG en GitHub | AG unificado |
|---|---|---|---|
| orb_nfeatures | 1000 | 1157 | 3135 |
| orb_scaleFactor | 1.2 | 1.457 | 1.534 |
| orb_nlevels | 6 | 5 | 9 |
| orb_patchSize | 19 | 32 | 49 |
| orb_fastThreshold | 10 | 18 | 36 |
| lowe_ratio | 0.75 | 0.615 | 0.508 |
| disp_min (px) | 2.0 | 9.99 | 8.25 |
| pnp_iterations | 200 | 382 | 356 |
| pnp_reproj_err (px) | 2.0 | 2.81 | 1.65 |
| min_pnp_inliers | 12 | 33 | 19 |
| floor_band | 0.35 | 0.319 | 0.229 |

## 1. KITTI 07 (con trayectoria real)

`comparar_versiones_kitti.py`. Cada versión corre su propio `visual_odometry.py`; solo se fijan
igual para todas las constantes de escala de la escena (salto máximo, piso, puntos lejanos).
Resultado completo en `resultados_versiones_kitti.md`; trayectorias en `fig_versiones_kitti.png`.

| Versión | ATE (m) | ATE / 694.7 m | RPE trasl. (m) | RPE rot. (°) | Cobertura | ATE vs. iniciales |
|---|---|---|---|---|---|---|
| Iniciales | 4.117 | 0.59 % | 0.0804 | 0.207 | 100 % | — |
| AG en GitHub | 9.700 | 1.40 % | 0.0845 | 0.253 | 100 % | +136 % |
| **AG unificado** | **1.464** | **0.21 %** | **0.0315** | 0.201 | 100 % | **−64 %** |

En KITTI, el AG unificado reduce el error 64 % respecto a los parámetros iniciales. La versión
que está hoy en GitHub empeora el resultado, porque se optimizó sobre una copia de la odometría
que ya no era igual al código real.

## 2. Sesiones del carrito (sin trayectoria real)

`comparar_sesion.py`. Corre los tres juegos sobre **la misma grabación**, sin escribir nada
en la sesión. No hay trayectoria real; se compara contra lo que se hizo con el carrito.

### `session_20261125_201349`: ida ~1.5 m, giro de ~180° y regreso

Esperado: ~1.5 m de ida, ~180° de giro y terminar cerca de la salida.

| | Iniciales | AG en GitHub | AG unificado |
|---|---|---|---|
| Frames con pose | **98.7 %** | 95.2 % | 78.8 % |
| Punto más lejano | 1.15 m | 1.34 m | 1.38 m |
| Giro neto | **+119°** | +76° | −5° |
| Distancia final a la salida | **0.86 m** | 1.34 m | 1.38 m |

### `session_20261125_203532`: línea recta

| | Iniciales | AG en GitHub | AG unificado |
|---|---|---|---|
| Frames con pose | **100 %** | 98.4 % | 65.4 % |
| Distancia recorrida | 4.55 m | 4.52 m | 2.18 m |
| Giro neto (esperado ~0°) | +4° | +2° | +4° |

En el carrito, los parámetros iniciales son los mejores. El AG unificado pierde frames en
cuanto baja la luz (en la recta, las esquinas detectadas caen de ~370 a ~20 con su umbral FAST
de 36, contra ~1000 de los iniciales) y en los giros en el lugar, donde pierde la rotación completa.

## Conclusión

El AG funciona como optimizador: en el problema que se le planteó (KITTI 07) mejora 64 % a los
parámetros iniciales. Pero esos parámetros **no se transfieren al carrito**. KITTI es una calle
iluminada y con mucha textura, donde casi no hay giros en el lugar; el cuarto del carrito es
oscuro, con piso brillante y giros sobre su eje. La aptitud solo midió KITTI, así que el AG
premió ser estricto con las esquinas, algo que en el carrito deja a la odometría sin puntos.

## Cómo elegir los parámetros en el carrito

`visual_odometry.py` tiene tres perfiles, que se eligen con la variable `VO_PERFIL`:

```bash
PI_IP=10.42.0.146 python client_2.py                       # iniciales = config. de Chris (default)
VO_PERFIL=ag PI_IP=10.42.0.146 python client_2.py          # mejor AG por generalización (semilla 4, 25-nov)
VO_PERFIL=ag_24nov PI_IP=10.42.0.146 python client_2.py    # AG unificado del 24-nov (sobreajustado)
```

Al arrancar, la odometría imprime cuál perfil está usando. Para comparar no hace falta grabar
dos veces: `comparar_sesion.py` corre todos los juegos sobre la misma grabación.

```bash
python analisis/comparar_sesion.py . captured_frames/session_XXXX
```

## Más pruebas

La validación en KITTI 06 y 09 (sobreajuste), las 4 semillas, la aptitud con curvas y el
entrenamiento con 07+06 están en `BITACORA_PRUEBAS.md` y `resultados_semillas.md`.
