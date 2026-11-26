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

**Resultados:** *(pendiente)*
