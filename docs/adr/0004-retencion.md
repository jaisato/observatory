# ADR-0004: Retención de 14 días y muestreo

- Estado: aceptado
- Fecha: 2026-11-14

## Decisión

Prometheus guarda 14 días (`--storage.tsdb.retention.time=14d`).

ClickHouse, cuando el perfil Langfuse está en marcha y se pide de forma explícita, aplica TTL de 14 días. En Langfuse 4.80 las columnas reales son `timestamp` en `traces` y `scores`, y `start_time` en `observations` y `events_core`. La tabla `event_log` de versiones anteriores no existe. MinIO expira `events/` y `media/` a los 14 días. El script `scripts/apply-retention.sh` imprime el plan y no toca los datos salvo `OBSERVATORY_APPLY_TTL=1`. En el stack local se aplicó el 15-nov-2026: las cuatro tablas tienen TTL y MinIO expira `events/` y `media/` a los 14 días.

El collector calcula métricas de span antes del tail sampling. Después conserva el 100 % de los errores, el 100 % de los spans de más de 3 segundos y el 10 % del resto.

`LANGFUSE_SKIP_FINAL_FOR_OTEL_PROJECTS=true` porque la ingestión es solo OpenTelemetry.

## Consecuencias

En un CX43 de 16 GiB el límite de ClickHouse es 6 GiB. Es el cgroup más grande: si se pasa, es el primero que mata el límite del contenedor. Langfuse web y worker tienen 2 GiB cada uno. La suma de límites del overlay de producción queda por debajo de 16 GiB, con margen para el sistema.
