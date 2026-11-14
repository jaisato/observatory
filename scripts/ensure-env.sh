#!/bin/sh
# Crea .env con secretos locales si no existe. No pisa un .env ya presente.
set -eu
cd "$(dirname "$0")/.."
if [ -f .env ]; then
  chmod 600 .env
  exit 0
fi
umask 077
enc="$(openssl rand -hex 32)"
salt="$(openssl rand -hex 16)"
nextauth="$(openssl rand -hex 32)"
pg="$(openssl rand -hex 16)"
ch="$(openssl rand -hex 16)"
redis="$(openssl rand -hex 16)"
minio="$(openssl rand -hex 16)"
gf="$(openssl rand -hex 12)"
lf="$(openssl rand -hex 12)"
sed \
  -e "s/^POSTGRES_PASSWORD=.*/POSTGRES_PASSWORD=${pg}/" \
  -e "s/^CLICKHOUSE_PASSWORD=.*/CLICKHOUSE_PASSWORD=${ch}/" \
  -e "s/^REDIS_AUTH=.*/REDIS_AUTH=${redis}/" \
  -e "s/^MINIO_ROOT_PASSWORD=.*/MINIO_ROOT_PASSWORD=${minio}/" \
  -e "s/^SALT=.*/SALT=${salt}/" \
  -e "s/^NEXTAUTH_SECRET=.*/NEXTAUTH_SECRET=${nextauth}/" \
  -e "s/^ENCRYPTION_KEY=.*/ENCRYPTION_KEY=${enc}/" \
  -e "s/^LANGFUSE_INIT_USER_PASSWORD=.*/LANGFUSE_INIT_USER_PASSWORD=${lf}/" \
  -e "s/^GF_SECURITY_ADMIN_PASSWORD=.*/GF_SECURITY_ADMIN_PASSWORD=${gf}/" \
  .env.example > .env
chmod 600 .env
echo "Escrito .env con permisos 0600. El token de Cloudflare sigue siendo el marcador."
