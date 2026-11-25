#!/bin/bash
#SBATCH --job-name=onl_py
#SBATCH --output=results/onl_py_%j.out
#SBATCH --error=results/onl_py_%j.err
#SBATCH --partition=core          # OBLIGATORIO: 'leve' está caída
#SBATCH --nodelist=laplace        # 96 CPU / 251 GB; fijo para tiempos comparables
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=16        # procesos de multiprocessing del script
#SBATCH --mem=32G
#
# Plantilla ONL para trabajos SOLO-PYTHON (numpy/scipy), sin motor de Lumerical:
# ensambles de ruido y barridos de la GNLSE o de la LLE.
#
# Corre con el python3 3.13.1 del contenedor de Lumerical, que es el entorno medido
# (numpy 2.2.2, scipy 1.14.1, matplotlib 3.10.0; SIN h5py ni pandas). No se ha medido
# si el python del host tiene numpy, y Docker no corre en el nodo de login, así que
# todo pasa por aquí. No se pide licencia.
#
# Uso (desde ~/juanes_sims/onl_<estudio>/):
#   JS_SCRIPT=mi_barrido.py JS_RUN_NAME=prueba sbatch --export=ALL run_python.slurm
#   JS_CONFIG_JSON='{"N_REALIZACIONES": 50}'  → el script lo lee de os.environ
#   JS_REANUDAR=<ruta del run anterior>       → copia checkpoint.csv y puntos/
# Derivado de fotonica-integrada/cluster/smoke_v261/{sonda_python,run_smoke_v261}.slurm.

set -euo pipefail
umask 000                         # el UID del contenedor no es el tuyo

IMAGE="${IMAGE:-local/lumerical-ubuntu24-f109-v1}"
PROJECT_DIR="${SLURM_SUBMIT_DIR:-$(pwd)}"
SCRIPT="${JS_SCRIPT:?falta JS_SCRIPT=<archivo.py>}"
RESULTS_ROOT="${PROJECT_DIR}/results"
RUN_NAME="${JS_RUN_NAME:-job_${SLURM_JOB_ID}_${SCRIPT%.py}}"
RUN_DIR="${RESULTS_ROOT}/${RUN_NAME}"
CONTAINER_NAME="onl_py_${SLURM_JOB_ID}"
CONTAINER_RUN_DIR="/tmp/onl_py_${SLURM_JOB_ID}"

mkdir -p "${RESULTS_ROOT}" "${RUN_DIR}"
chmod 777 "${RESULTS_ROOT}" "${RUN_DIR}"
cp "${PROJECT_DIR}"/*.py "${RUN_DIR}/"
if [ -n "${JS_REANUDAR:-}" ]; then
  cp -r "${JS_REANUDAR}/checkpoint.csv" "${JS_REANUDAR}/puntos" "${RUN_DIR}/" 2>/dev/null || true
fi
chmod -R ugo+rwX "${RUN_DIR}"

echo "Job ${SLURM_JOB_ID} en $(hostname) · script ${SCRIPT} · run ${RUN_DIR} · cpus ${SLURM_CPUS_PER_TASK}"

sync_results() {
  if docker exec -u 0 "${CONTAINER_NAME}" test -d "${CONTAINER_RUN_DIR}" >/dev/null 2>&1; then
    docker exec -u 0 "${CONTAINER_NAME}" tar -C "${CONTAINER_RUN_DIR}" -cf - . \
      | tar -C "${RUN_DIR}" -xf - || true
  fi
}
# Vigía: cada 120 s trae el log y el checkpoint. El glob se expande DENTRO del
# contenedor con bash -c (con docker exec sin shell no copia nada; job 2842 de la tesis).
sync_logs() {
  docker exec -u 0 "${CONTAINER_NAME}" bash -c \
    "cd '${CONTAINER_RUN_DIR}' && tar -cf - --ignore-failed-read *.log checkpoint.csv 2>/dev/null" \
    | tar -C "${RUN_DIR}" -xf - 2>/dev/null || true
}
cleanup() {
  kill "${VIGIA:-0}" 2>/dev/null || true
  sync_results
  docker logs "${CONTAINER_NAME}" > "${RUN_DIR}/container.log" 2>&1 || true
  docker rm -f "${CONTAINER_NAME}" >/dev/null 2>&1 || true
  chmod -R ugo+rwX "${RUN_DIR}" >/dev/null 2>&1 || true
}
trap cleanup EXIT

docker rm -f "${CONTAINER_NAME}" >/dev/null 2>&1 || true
docker run -d --name "${CONTAINER_NAME}" --shm-size=8g --cpus="${SLURM_CPUS_PER_TASK}" "${IMAGE}"

docker exec -u 0 "${CONTAINER_NAME}" bash -lc "mkdir -p '${CONTAINER_RUN_DIR}'"
docker cp "${RUN_DIR}/." "${CONTAINER_NAME}:${CONTAINER_RUN_DIR}/"
docker exec -u 0 "${CONTAINER_NAME}" chmod -R ugo+rwX "${CONTAINER_RUN_DIR}"

( while sleep 120; do sync_logs; done ) & VIGIA=$!

# El entorno del host NO cruza al contenedor: las variables se inyectan aquí.
docker exec "${CONTAINER_NAME}" bash -lc \
  "cd '${CONTAINER_RUN_DIR}' && source /etc/profile.d/lumerical.sh && \
   JS_RUN_DIR='${CONTAINER_RUN_DIR}' SLURM_JOB_ID='${SLURM_JOB_ID}' \
   JS_CPU='${SLURM_CPUS_PER_TASK}' JS_CONFIG_JSON='${JS_CONFIG_JSON:-}' \
   python3 -u '${SCRIPT}' > '${SCRIPT%.py}.log' 2>&1"
RC=$?

sync_results
find "${RUN_DIR}" -maxdepth 1 -type f -printf "%f %s bytes\n" | sort
# Marcador SOLO si el script terminó bien (un marcador incondicional mintió en la tesis).
[ "${RC}" -eq 0 ] && echo "ONL_PY_OK" || { echo "ONL_PY_FALLO rc=${RC}" >&2; exit 1; }
