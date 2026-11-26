#!/usr/bin/env bash
# correr_noche.sh - Corridas de la noche del 25-nov-2026 (todo se guarda en el repo).
#
#   0. Espera a que RAFT termine la disparidad de KITTI 06 (1101 archivos).
#   1. Validacion de sobreajuste: evalua en KITTI 06 las tres versiones de parametros
#      (analisis/comparar_versiones_kitti.py --seq 06).
#   2. AG con 4 semillas independientes (1..4), aptitud estandar, 40 min cada una,
#      sin sembrar con corridas anteriores, para medir cuanto varia el mejor cromosoma.
#   3. AG con la aptitud "curvas" (mas peso a la rotacion, RPE en tramos de 10 frames), 45 min.
#
# Cada paso escribe su salida en GA/bitacora_noche/<paso>.log; los resultados del AG
# quedan en GA/resultados_<fecha>_<etiqueta>/ como siempre.
#
# Uso (desde GA/):  nohup bash correr_noche.sh > bitacora_noche/correr_noche.log 2>&1 &
set -u
cd "$(dirname "$0")"
PY=${PY:-../../.venv/bin/python}
LOG=bitacora_noche
mkdir -p "$LOG"
DISP=disparidad_06
sello() { date +"%Y-%m-%d %H:%M:%S"; }

echo "[$(sello)] 0. Esperando la disparidad de KITTI 06..."
while [ "$(ls "$DISP"/*_disp.npy 2>/dev/null | wc -l)" -lt 1101 ] || pgrep -f "disparidad.py --carpeta" >/dev/null; do
    sleep 30
done
echo "[$(sello)] 0. Disparidad lista: $(ls "$DISP"/*_disp.npy | wc -l) archivos"

echo "[$(sello)] 1. Validacion en KITTI 06"
(cd .. && "$PY" analisis/comparar_versiones_kitti.py --seq 06) > "$LOG/1_validacion_kitti06.log" 2>&1
echo "[$(sello)] 1. Listo (codigo $?)"

for s in 1 2 3 4; do
    echo "[$(sello)] 2. AG semilla $s (aptitud estandar, 40 min)"
    "$PY" -u correr_ga_presupuesto.py --minutos 40 --amplio --todo-el-equipo \
        --seed "$s" --sin-sembrar-previos --aptitud estandar --etiqueta "semilla$s" \
        > "$LOG/2_semilla$s.log" 2>&1
    echo "[$(sello)] 2. Semilla $s lista (codigo $?)"
done

echo "[$(sello)] 3. AG con aptitud curvas (45 min)"
"$PY" -u correr_ga_presupuesto.py --minutos 45 --amplio --todo-el-equipo \
    --seed 1 --sin-sembrar-previos --aptitud curvas --etiqueta curvas \
    > "$LOG/3_curvas.log" 2>&1
echo "[$(sello)] 3. Curvas lista (codigo $?)"
echo "[$(sello)] FIN"
