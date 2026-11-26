# Bitácora de pruebas: AG contra configuración inicial

Registro central de las pruebas del 24 y 25 de noviembre de 2026. Para cada prueba se anota
dónde están sus datos, cómo se corrió y qué resultó.

---

## 1. Dónde están los datos de cada prueba

Ruta base del repo: `3D_mapping_Car/`. Los datos pesados no se suben a git (ver `.gitignore`);
viven en `Datos evolutivo/` y se enlazan.

| # | Prueba | Fecha | Datos de entrada | Resultados | Cómo reproducirla |
|---|---|---|---|---|---|
| P1 | AG unificado, 60 min, 20 procesos | 24-nov | KITTI 07: `GA/07/` (imágenes), `GA/disparidad/` (RAFT), `GA/07.txt` | `GA/resultados_20261124_213232/` (`reporte_GA.md`, `best_vo_params.json`, `ga_history.csv`, `individuos.csv`) | `cd GA && python correr_ga_presupuesto.py --minutos 60 --amplio --todo-el-equipo` |
| P2 | Versiones del código en KITTI 07 (antes del AG, AG en GitHub, AG unificado) | 25-nov | KITTI 07 | `analisis/resultados_versiones_kitti.md` / `.json`, `analisis/fig_versiones_kitti.png` | `python analisis/comparar_versiones_kitti.py` |
| P3 | Carrito: ida ~1.5 m, giro ~180° y regreso | 25-nov | `captured_frames/session_20261125_201349/` (393 frames, 1280×720, disparidad RAFT) | Tabla de la sección 2 | `python analisis/comparar_sesion.py . captured_frames/session_20261125_201349` |
| P4 | Carrito: línea recta | 25-nov | `captured_frames/session_20261125_203532/` (365 frames) | Tabla de la sección 2 | `python analisis/comparar_sesion.py . captured_frames/session_20261125_203532` |
| P5 | Validación en KITTI 06 (sobreajuste) | 25-nov | KITTI 06 (raw `2011_09_30_drive_0020`, frames 0–1100), disparidad RAFT calculada en la laptop | Sección 3 | Sección 3 |
| — | Sesión incompleta (descartada) | 24-nov | `captured_frames/session_20261124_231018/` | Solo 107 de 294 disparidades: la cámara se desconectó durante la grabación | — |

Hardware de todas las pruebas: laptop Intel Core i9-12900H (20 hilos), 38.9 GB de RAM, GPU
NVIDIA RTX 3070 Ti Laptop (solo para RAFT).

---

## 2. Configuración de Chris (parámetros iniciales)

Son los parámetros con los que el carrito mapeó bien el cuarto de Chris. Están en los commits
de Christofer Castañeda del 18-oct-2026 (`4df190c` "Código completo" y `8389587`
"Documentación V2") y siguen igual hasta `b049107`, el último commit antes del AG. En el código
es el perfil `iniciales` (`VO_PERFIL=iniciales`, ver `PERFIL_INICIALES` en `visual_odometry.py`).

### Valores

| Parámetro | Config. de Chris (iniciales) | AG en GitHub (`ff52825`) | AG unificado (`7ece09a`) |
|---|---|---|---|
| orb_nfeatures | 1000 | 1157 | 3135 |
| orb_scaleFactor | 1.2 | 1.457 | 1.534 |
| orb_nlevels | 6 | 5 | 9 |
| orb_patchSize / edgeThreshold | 19 | 32 | 49 |
| orb_fastThreshold | 10 | 18 | 36 |
| lowe_ratio | 0.75 | 0.615 | 0.508 |
| disp_min (px) | 2.0 | 9.99 | 8.25 |
| pnp_iterations | 200 | 382 | 356 |
| pnp_reproj_err (px) | 2.0 | 2.81 | 1.65 |
| min_pnp_matches / inliers | 12 | 33 | 19 |
| floor_band | 0.35 | 0.319 | 0.229 |

### Resultados en KITTI 07 (P2, con trayectoria real; secuencia usada para entrenar el AG)

| | Config. de Chris | AG en GitHub | AG unificado |
|---|---|---|---|
| ATE (m) | 4.117 | 9.700 | **1.464** |
| ATE / recorrido (694.7 m) | 0.59 % | 1.40 % | **0.21 %** |
| RPE traslación (m) | 0.0804 | 0.0845 | **0.0315** |
| RPE rotación (°) | 0.207 | 0.253 | **0.201** |
| Cobertura | 100 % | 100 % | 100 % |
| ATE vs. config. de Chris | — | +136 % | **−64 %** |

### Resultados en el carrito (P3 y P4, sin trayectoria real)

| | Config. de Chris | AG en GitHub | AG unificado |
|---|---|---|---|
| **P3 ida y vuelta**, frames con pose | **98.7 %** | 95.2 % | 78.8 % |
| P3 giro neto (esperado ~180°) | **+119°** | +76° | −5° |
| P3 distancia final a la salida (esperado ~0) | **0.86 m** | 1.34 m | 1.38 m |
| **P4 recta**, frames con pose | **100 %** | 98.4 % | 65.4 % |
| P4 distancia recorrida | 4.55 m | 4.52 m | 2.18 m |

Observaciones de P3 y P4: el cuarto estaba poco iluminado (el brillo medio bajó de 81 a 32 durante
la recta), con piso brillante que refleja y puertas de vidrio. Con `orb_fastThreshold` = 36, el AG
unificado detecta ~20 esquinas en las zonas oscuras, contra ~1000 de la configuración de Chris.

---

## 3. Nueva base de datos: KITTI 06 (validación de sobreajuste)

**Por qué:** el AG se entrenó solo con KITTI 07. Para saber si los parámetros generalizan o solo
se ajustaron a esa ruta, se evalúan **sin volver a entrenar** en otra secuencia. Así lo planteó el
primer avance (PF01): validar "sobre un segmento de KITTI distinto al usado durante la
optimización". El segundo avance (PF02) solo usó la secuencia 07, primeras 1,100 imágenes, así
que la 06 no se había usado antes.

**Por qué la 06:** es del mismo día que la 07 (2011-09-30, misma calibración de cámara) y casi del
mismo tamaño (1101 frames), pero es otra ruta. Si el error cambia, es por el recorrido y no
por la cámara.

**Preparación:**
- Imágenes: recorrido raw `2011_09_30_drive_0020` (es la secuencia 06 de odometría), cámaras
  `image_02` e `image_03` rectificadas, frames 0–1100. Fuente: servidor oficial de KITTI.
- Trayectoria real: `poses/06.txt` de `data_odometry_poses.zip`.
- Calibración: `P_rect_02` y `P_rect_03` de `calib_cam_to_cam.txt`.
- Disparidad: RAFT-Stereo de la laptop (`carrito_v2/corrercudapytorch/disparidad.py`, modelo
  `raftstereo-middlebury.pth`, 32 iteraciones), el mismo procedimiento que la 07. Se verificó
  recalculando el frame 0 de la 07: diferencia de 0.0000 px con la disparidad original.

**Resultados (25-nov, 22:10)** — `analisis/resultados_versiones_kitti06.md`, `fig_versiones_kitti06.png`,
`GA/bitacora_noche/1_validacion_kitti06.log`. Recorrido real de la 06: 1232.9 m.

| Versión | ATE 07 (m) (entrenamiento) | ATE 06 (m) (validación) | RPE trasl. 06 (m) | RPE rot. 06 (°) | Cobertura 06 | ATE 06 vs. Chris |
|---|---|---|---|---|---|---|
| Config. de Chris (`b049107`) | 4.117 | **13.155** | **0.0989** | **0.141** | 100 % | — |
| AG en GitHub (`ff52825`) | 9.700 | 99.642 | 1.6037 | 0.238 | 79.9 % | +657 % |
| AG unificado (`7ece09a`) | **1.464** | 16.212 | 0.5931 | 0.151 | 97.1 % | +23 % |

**Conclusión: sí hay sobreajuste.** El AG unificado mejora 64 % en la 07, con la que se entrenó,
pero en la 06 es 23 % peor que la configuración de Chris. Su error entre frames (RPE de
traslación) es seis veces mayor y pierde el 3 % de los frames. Los parámetros se ajustaron a la
ruta de la 07. La versión que está en GitHub falla todavía más (+657 %).

### Confirmación en KITTI 09 (25-nov, 23:35)

KITTI 09 (raw `2011_09_30_drive_0033`, 1591 frames, 1705 m, misma calibración; ningún AG la usa
para entrenar). `analisis/resultados_versiones_kitti09.md`, `fig_versiones_kitti09.png`.

| Versión | ATE 09 (m) | ATE / recorrido | RPE trasl. (m) | RPE rot. (°) | Cobertura | vs. Chris |
|---|---|---|---|---|---|---|
| Config. de Chris (`b049107`) | **18.781** | 1.10 % | **0.0592** | **0.216** | 100 % | — |
| AG en GitHub (`ff52825`) | 59.500 | 3.49 % | 0.8075 | 0.593 | 95.0 % | +217 % |
| AG unificado (`7ece09a`) | 46.186 | 2.71 % | 0.5705 | 0.530 | 97.5 % | +146 % |

La 09 confirma el sobreajuste con más fuerza que la 06: los parámetros entrenados solo con la 07
son más del doble de malos que la configuración de Chris en una ruta nueva.

---

## 4. Corridas de la noche del 25-nov

Plan, en `GA/correr_noche.sh` y `GA/correr_noche_paso4.sh`, con bitácoras en `GA/bitacora_noche/`:

| Paso | Qué | Para qué |
|---|---|---|
| 2 | AG con 4 semillas independientes (1–4), aptitud estándar, KITTI 07, 40 min cada una, 20 procesos | Medir cuánto varía el mejor cromosoma entre corridas (propuesta de Ivan) |
| 3 | AG con aptitud "curvas" (RPE de rotación con peso 1.0 en tramos de 10 frames), 45 min | Ver si castigar más los giros mejora la odometría (propuesta de Ivan) |
| 4a | AG entrenado con KITTI 07 + 06 a la vez (aptitud = promedio), 60 min | Atacar el sobreajuste encontrado en la sección 3 |
| 4b | Prueba en KITTI 09 (raw `2011_09_30_drive_0033`, 1591 frames, misma calibración) | Secuencia que ningún AG usa para entrenar: comparación justa de todas las variantes |

Al final, `analisis/analizar_semillas.py` evalúa todas las variantes con las mismas métricas
(KITTI 07, 06 y 09, y las dos sesiones del carrito) y elige la que menos error tiene en la 09.

Incidencias de la noche:
- 22:05: el primer intento de la semilla 1 arrancó con solo 8 procesos. El planificador medía la
  RAM "libre" y no la "disponible", y la caché de disco ocupaba ~23 GB tras leer KITTI. Se corrigió
  (`ram_libre_gb` usa `MemAvailable`), se borró ese intento y se relanzó con 20 procesos.
- 22:05: la validación en la 06 no corrió desde la cadena por una ruta relativa a Python mal
  armada en `correr_noche.sh`. Se corrigió y se corrió a mano a las 22:10.

### Resultados (26-nov, 02:00)

Todas las métricas las recalculó `analisis/analizar_semillas.py` con el mismo código y los
mismos datos. Tablas completas en `analisis/resultados_semillas.md`; figuras en
`analisis/fig_semillas_genes.png` y `fig_semillas_convergencia.png`. Carpetas de cada corrida:
`GA/resultados_20261125_*_semilla{1..4}/`, `GA/resultados_20261126_002932_curvas/` y
`GA/resultados_20261126_010853_multi0706/`.

**KITTI** (ATE en metros; la 09 no la usó ninguna corrida para entrenar):

| Configuración | ATE 07 (entrenamiento) | ATE 06 | ATE 09 (prueba) | Cobertura 09 | 09 vs. Chris |
|---|---|---|---|---|---|
| Config. de Chris | 4.117 | 13.155 | 18.781 | 100 % | — |
| Semilla 1 | 1.500 | 59.540 | 58.585 | 94.7 % | +212 % |
| Semilla 2 | 1.420 | 93.758 | 88.875 | 90.4 % | +373 % |
| Semilla 3 | 1.411 | 8.419 | 12.196 | 100 % | −35 % |
| **Semilla 4** | 1.617 | 8.550 | **12.040** | 100 % | **−36 %** |
| Aptitud curvas | 1.439 | 39.623 | 82.193 | 95.7 % | +338 % |
| Entrenado 07+06 | 1.975 | 6.211 *(entrenamiento)* | 19.423 | 99.2 % | +3 % |
| Unificado 24-nov | 1.464 | 16.408 | 46.234 | 97.5 % | +146 % |

**Carrito** (sin trayectoria real):

| Configuración | Ida y vuelta: frames | Ida y vuelta: giro (esperado ~180°) | Recta: frames | Recta: distancia |
|---|---|---|---|---|
| **Config. de Chris** | **98.7 %** | **+117°** | **100 %** | 4.60 m |
| Semilla 1 | 53.6 % | −13° | 30.2 % | 0.89 m |
| Semilla 2 | 56.4 % | −20° | 36.8 % | 1.22 m |
| Semilla 3 | 57.4 % | −24° | 39.3 % | 1.46 m |
| Semilla 4 | 88.8 % | +54° | 84.1 % | 3.36 m |
| Aptitud curvas | 22.2 % | 0° | 17.3 % | 0.10 m |
| Entrenado 07+06 | 79.8 % | +2° | 78.0 % | 2.99 m |
| Unificado 24-nov | 78.8 % | −6° | 65.1 % | 2.21 m |

**Variabilidad entre semillas** (rango normalizado: 0 = las 4 semillas dan el mismo valor, 1 = de
un extremo al otro del rango): `orb_nlevels` 0.73, `pnp_iterations` 0.72, `floor_band` 0.66,
`min_pnp_inliers` 0.53, `lowe_ratio` 0.47, `floor_ransac_mm` 0.45, `orb_nfeatures` 0.32,
`orb_fastThreshold` 0.23, `pnp_reproj_err` 0.23, `disp_min` 0.21, `orb_patchSize` 0.17,
`orb_scaleFactor` 0.15. Las 4 semillas convergen en 12 a 15 generaciones a un fitness parecido
en la 07 (1.46 a 1.67), pero con cromosomas muy distintos.

### Conclusiones

1. **El fitness en la 07 no predice cómo generaliza un cromosoma.** Las 4 semillas quedan casi
   empatadas en la 07 (ATE 1.41 a 1.62 m), pero en la 09 van de 12.0 m (semilla 4) a 88.9 m
   (semilla 2). Hay muchos cromosomas casi igual de buenos en la 07 (los genes varían mucho entre
   semillas) y solo algunos funcionan en otras rutas. Esto respalda lo que planteó Ivan: el espacio
   es amplio y una sola secuencia no basta para distinguir los buenos.
2. **Con selección por validación, el AG sí mejora a la configuración de Chris.** Las semillas 3 y 4
   reducen el error 35 % en la 06 y en la 09, dos secuencias que el AG nunca vio. El problema no era
   el AG, sino elegir el mejor individuo usando solo la secuencia de entrenamiento.
3. **La aptitud con curvas empeoró todo.** Peso 1.0 a la rotación en tramos de 10 frames: +338 % en
   la 09 y 17 a 22 % de frames en el carrito. Castigar más la rotación llevó al AG a parámetros todavía
   más estrictos.
4. **Entrenar con 07+06 redujo el sobreajuste, pero no lo eliminó.** En la 09 queda casi igual que la
   configuración de Chris (+3 %). Solo alcanzó 6 generaciones en 60 min porque cada evaluación procesa
   el doble de frames.
5. **En el carrito, la configuración de Chris sigue siendo la mejor.** La semilla 4 es la mejor variante
   del AG (89 % y 84 % de frames), pero aún pierde frames y solo marca +54° del giro de ~180°. La
   diferencia de dominio (cuarto oscuro, piso brillante, giros en el lugar) no está en KITTI.

### Decisión

- **Ganador del AG: semilla 4** (menor ATE en la 09, y la mejor variante del AG en el carrito). Sus
  valores quedan como perfil `ag` en `visual_odometry.py`.
- **El carrito usa por defecto la configuración de Chris** (`VO_PERFIL` sin definir = `iniciales`),
  porque el ganador sigue siendo peor en las sesiones reales. Así se acordó antes de la noche.
- El AG unificado del 24-nov queda como perfil `ag_24nov`, solo para comparar.

```bash
PI_IP=10.42.0.146 python client_2.py                 # config. de Chris (default)
VO_PERFIL=ag PI_IP=10.42.0.146 python client_2.py    # mejor AG (semilla 4)
```

> **Aclaración sobre la selección:** la semilla 4 se eligió por su ATE en la 09, así que su −36 % en
> la 09 no es una prueba independiente (se usó la misma secuencia para elegir y para medir). Con el
> protocolo estricto (elegir con la 06 y probar en la 09) gana la semilla 3 (ATE 8.42 m en la 06),
> que en la 09 da 12.20 m (−35 % contra Chris). La conclusión en KITTI no cambia, pero el número
> independiente es el de la semilla 3.

---

## 5. Diagnóstico: por qué sobreajusta el AG del 24-nov

Scripts: `analisis/diagnostico_overfitting.py` (frame por frame) y `analisis/ablacion_overfitting.py`
(un parámetro a la vez). Resultados en `analisis/diagnostico_overfitting.md`, `ablacion_overfitting.md`
y `fig_diagnostico_overfitting.png`.

### Frame por frame (KITTI 07 y 06)

| | Chris 07 | AG 07 | Chris 06 | AG 06 |
|---|---|---|---|---|
| Esquinas ORB por frame (mediana) | 1000 | 2191 | 1000 | 2141 |
| Inliers de PnP (mediana) | 331 | 254 | 215 | 88 |
| Frames fallidos | 0 | 0 | 0 | 40 |
| Error por paso, mediana (m) | 0.021 | 0.023 | 0.058 | 0.048 |
| Error por paso, percentil 99 (m) | 0.102 | 0.086 | 0.300 | 0.192 |

- Cuando sí estima, el AG **no** es peor: en la 06 su error por paso es incluso menor que el de Chris.
- El problema son **40 frames fallidos en 7 rachas de 5 a 10 frames** (frames 428–775), en tramos
  rectos y rápidos (1.42 m por frame contra 1.20 en el resto, sin giro). En esos frames el AG detecta
  ~2175 esquinas, pero **ningún punto llega a PnP**: no alcanza el mínimo de 19 emparejamientos con
  profundidad. Chris tiene 136 inliers en esos mismos frames.
- Dentro de esas rachas hay **54.1 m de movimiento real** que el AG no registra (cada 5 fallos seguidos
  la odometría reinicia la referencia y pierde el movimiento del hueco). Eso explica su ATE más alto.
- No es la iluminación ni la textura: la 06 tiene brillo parecido a la 07 (92 contra 93) y los frames
  problemáticos tienen incluso más textura que el resto (560 contra 490).

### Ablación (un parámetro del AG a la vez al valor de Chris)

| Variante | ATE 07 (m) | ATE 06 (m) | Frames sin pose en 06 |
|---|---|---|---|
| AG 24-nov sin cambios | 1.464 | 16.408 | 32 |
| `min_pnp_inliers` 19 → 12 | **1.464** | **7.399** | **0** |
| `disp_min` 8.25 → 2.0 | 1.949 | 10.208 | 0 |
| `lowe_ratio` 0.51 → 0.75 | 2.374 | 8.701 | 0 |
| `orb_fastThreshold` 36 → 10 | 1.836 | 30.001 | 48 |
| Config. de Chris | 4.117 | 13.155 | 0 |

**Causa:** el mínimo de 19 inliers. Bajarlo a 12 no cambia nada en la 07 (1.464 m, idéntico) y en la
06 elimina todos los fallos y baja el ATE de 16.4 a 7.4 m. En la 07 nunca hubo un frame con menos de
19 puntos válidos, así que la aptitud no tenía forma de "ver" ese gen y el AG lo dejó en un valor que
solo es inofensivo en esa ruta. Los filtros estrictos (`disp_min` alto y Lowe bajo) sí mejoran la 07,
pero dejan menos puntos por frame, y en los tramos rectos y rápidos de la 06 (donde casi todo lo
emparejado está lejos) quedan por debajo de 19. Esto es sobreajuste en sentido literal: el AG ajustó
los parámetros a las condiciones de la 07 y dejó sin restricción los que esa ruta nunca puso a prueba.

