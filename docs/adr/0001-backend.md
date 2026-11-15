# ADR-0001: Langfuse self-host pinneado, Phoenix solo como comparación

- Estado: aceptado
- Fecha: 2026-11-14

## Decisión

Observatory opera Langfuse self-host. El tag pinneado es `4.80.0` (`docker.langfuse.com/langfuse/langfuse` y `langfuse-worker`). El compose oficial de esa línea ya no es el v3 del brief: la release vigente el 14-nov-2026 es v4. ClickHouse queda en `clickhouse/clickhouse-server:26.3.62.3`, la imagen que fija el compose oficial. Postgres `17.6-alpine`, Redis `7.4.6-alpine`. MinIO es `cgr.dev/chainguard/minio` fijado al digest `sha256:18c8fa28697b25e0f34c6faae171079e88a03efb8e76a21d3b5d07b4e3cbef3e` (15-nov-2026). `minio/minio` ya no está en Docker Hub. El arranque crea el bucket `langfuse` en el volumen.

No se arrastra `latest`. No se despliega el AI gateway de Langfuse.

Phoenix (`arizephoenix/phoenix:version-8.13.0`) existe en `compose.phoenix.yaml` para la comparación y no entra en `make up`.

## Alternativas

- Langfuse Cloud EU. Ya es la decisión de otras apps del portfolio cuando la VM no cabe. Aquí el producto es operar la plataforma, así que el self-host es el camino. Cloud sigue siendo el recorte si la VPS no puede con ClickHouse.
- Un CX33 de 8 GiB. El sizing de Langfuse pide del orden de 16 GiB en una sola máquina. La demo pública apunta a un CX43 (8 vCPU, 16 GiB, unos 16 €/mes, stock limitado). Este portátil tiene 47 GiB y sí puede levantar el perfil `langfuse`.

## Consecuencias

`make up` solo levanta collector, Prometheus, Grafana y el exportador de coste. `make up-langfuse` añade el perfil pesado. La CI no arranca Langfuse.
