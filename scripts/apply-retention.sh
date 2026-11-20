#!/bin/sh
# Aplica TTL de 14 días en ClickHouse y la expiración de MinIO.
# Por defecto solo imprime. OBSERVATORY_APPLY_TTL=1 lo ejecuta contra el compose en marcha.
set -eu
cd "$(dirname "$0")/.."
echo "ClickHouse: traces y scores por timestamp; observations y events_core por start_time. 14 días."
echo "MinIO: prefijos events/ y media/, expiración a 14 días."
if [ "${OBSERVATORY_APPLY_TTL:-0}" != "1" ]; then
  echo "Dry-run. Exporta OBSERVATORY_APPLY_TTL=1 para aplicarlo."
  exit 0
fi
compose="docker compose --env-file .env -f compose.yaml -f compose.langfuse.yaml --profile langfuse"
$compose exec -T clickhouse clickhouse-client --multiquery < clickhouse/ttl.sql
$compose exec -T minio sh -c '
  mc alias set local http://127.0.0.1:9000 "$MINIO_ROOT_USER" "$MINIO_ROOT_PASSWORD" >/dev/null
  mc ilm rule add --expire-days 14 local/langfuse --prefix "events/" || true
  mc ilm rule add --expire-days 14 local/langfuse --prefix "media/" || true
  mc ilm rule ls local/langfuse
'
