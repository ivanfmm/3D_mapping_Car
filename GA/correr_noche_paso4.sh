#!/usr/bin/env bash
# correr_noche_paso4.sh - Paso 4 de la noche del 25-nov-2026 (se agrego tras encontrar sobreajuste).
#
# La validacion en KITTI 06 mostro que el AG entrenado solo con la 07 empeora en otra ruta
# (ATE 16.2 m contra 13.2 m de la config. de Chris). Para atacarlo:
#   4a. AG entrenado con KITTI 07 + 06 a la vez (aptitud = promedio), 60 min, 20 procesos.
#   4b. Prueba final en KITTI 09 (nadie la usa para entrenar) de las tres versiones del repo.
# Espera a que termine correr_noche.sh (semillas y curvas) y el RAFT de la 09.
#
# Uso (desde GA/):  bash correr_noche_paso4.sh > bitacora_noche/correr_noche_paso4.log 2>&1
set -u
cd "$(dirname "$0")"
PY=${PY:-$(cd ../.. && pwd)/.venv/bin/python}
LOG=bitacora_noche
sello() { date +"%Y-%m-%d %H:%M:%S"; }
N09=$(grep -c . 09.txt 2>/dev/null || echo 1591)

echo "[$(sello)] 4. Esperando a que termine correr_noche.sh y el RAFT de KITTI 09 ($N09 frames)..."
until grep -q "FIN" "$LOG/correr_noche.log" 2>/dev/null \
      && [ "$(ls disparidad_09/*_disp.npy 2>/dev/null | wc -l)" -ge "$N09" ]; do
    sleep 60
done

echo "[$(sello)] 4a. AG entrenado con KITTI 07+06 (60 min)"
"$PY" -u correr_ga_presupuesto.py --minutos 60 --amplio --todo-el-equipo \
    --seed 1 --sin-sembrar-previos --aptitud estandar --secuencias 07,06 --etiqueta multi0706 \
    > "$LOG/4a_multi0706.log" 2>&1
echo "[$(sello)] 4a. Listo (codigo $?)"

echo "[$(sello)] 4b. Prueba final en KITTI 09"
(cd .. && "$PY" analisis/comparar_versiones_kitti.py --seq 09) > "$LOG/4b_validacion_kitti09.log" 2>&1
echo "[$(sello)] 4b. Listo (codigo $?)"
echo "[$(sello)] FIN"
