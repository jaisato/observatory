# Despliegue en Hetzner y Cloudflare

No se crea la VPS desde este repositorio. Cuando exista, el procedimiento es este.

## Máquina

- Hetzner CX43 si hay stock: 8 vCPU, 16 GiB, 160 GiB. Un CX33 de 8 GiB no entra en el perfil Langfuse.
- Ubuntu con Docker Engine nativo y el plugin Compose. Sin Kubernetes.
- El código vive en `/opt/observatory`: `git clone https://github.com/jaisato/observatory.git` (el repositorio es público desde el 6-12-2026).

## Secretos

```bash
make env
chmod 600 .env
```

Sustituye en `.env`:

- `CLOUDFLARE_TUNNEL_TOKEN` por el token del túnel.
- `PUBLIC_HOST=observatory.jasato.com`, que es el valor del ejemplo.
- Contraseñas de Postgres, ClickHouse, Redis, MinIO, Grafana y el usuario inicial de Langfuse.
- `LANGFUSE_OTLP_AUTH` por `Basic` más el base64 de `pk:sk` del proyecto.

El `.env` no se commitea.

## Arranque

```bash
docker compose --env-file .env \
  -f compose.yaml -f compose.langfuse.yaml -f compose.prod.yaml \
  --profile langfuse --profile prod up -d
```

`restart: unless-stopped`: un reinicio de la VPS los levanta. Un `docker stop` los deja parados.

## DNS

En Cloudflare Zero Trust, un túnel con el token anterior. Hostname público:

- `observatory.jasato.com` → `http://grafana:3000`

Grafana, en el overlay de producción, permite lectura anónima de los paneles agregados. No hay drill-down a una traza.

Langfuse escucha solo en `127.0.0.1:3000` de la VPS. Se abre con un túnel SSH, no con el hostname público:

```bash
ssh -L 3000:127.0.0.1:3000 usuario@la-vps
```

`NEXTAUTH_URL` se queda en `http://127.0.0.1:3000`.

## Retención

Con el perfil Langfuse sano:

```bash
set -a
. ./.env
set +a
OBSERVATORY_APPLY_TTL=1 ./scripts/apply-retention.sh
```

Revisa el error de ClickHouse. Si la columna temporal del esquema 4.80.0 no se llama `timestamp`, corrige `clickhouse/ttl.sql` antes de repetir. La regla de MinIO está en `minio/lifecycle.json`.

## Qué se queda corto primero

En el overlay, ClickHouse tiene un límite de 6 GiB y es el cgroup más grande. Si el contenedor se pasa, ese es el que muere. Web y worker de Langfuse tienen 2 GiB cada uno.
