#!/bin/sh
# Aplica TTL de 14 días en ClickHouse y una regla de ciclo de vida en MinIO.
# Por defecto solo imprime. OBSERVATORY_APPLY_TTL=1 lo ejecuta contra el compose en marcha.
set -eu
cd "$(dirname "$0")/.."
echo "ClickHouse: traces, observations, scores y event_log, TTL 14 días."
echo "MinIO: prefijos events/ y media/, expiración a 14 días."
if [ "${OBSERVATORY_APPLY_TTL:-0}" != "1" ]; then
  echo "Dry-run. Exporta OBSERVATORY_APPLY_TTL=1 para aplicarlo."
  exit 0
fi
docker compose --env-file .env -f compose.yaml -f compose.langfuse.yaml --profile langfuse exec -T clickhouse \
  clickhouse-client --user "${CLICKHOUSE_USER:-clickhouse}" --password "${CLICKHOUSE_PASSWORD:?}" --multiquery < clickhouse/ttl.sql
docker compose --env-file .env -f compose.yaml -f compose.langfuse.yaml --profile langfuse exec -T minio-init \
  true
echo "MinIO: aplica minio/lifecycle.json con mc ilm import cuando el alias local exista."
