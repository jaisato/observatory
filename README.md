# Observatory

Plataforma LLMOps que observa el portfolio: trazas OpenTelemetry sin cuerpo de prompt, coste, evals con puerta en CI y un red-team determinista en castellano y catalán.

El host público previsto es `https://observatory.jasato.com`. Grafana muestra agregados. Langfuse queda en el loopback de la VPS, con login.

## Problema

Varias aplicaciones LLM no dicen qué versión degradó la calidad, cuánto cuesta cada feature ni si el guardia bloquea ataques sin tumbar preguntas benignas.

## Arquitectura

```text
ejemplos (gateway, RAG RGPD)
  OTLP, sin prompt ni respuesta
        │
        ▼
OTel Collector
  ├─ métricas de span, antes del muestreo → Prometheus → Grafana
  ├─ tail sampling: 100 % errores, 100 % > 3 s, 10 % del resto
  └─ perfil langfuse → Langfuse /api/public/otel
        Postgres, ClickHouse 26.3.62.3, Redis, MinIO
```

El coste en dólares va en `observatory.cost.usd`. No se usa un atributo `gen_ai.*` inventado. Las convenciones GenAI que se copian son las que ya emiten las instrumentaciones (modelo y tokens), no el opt-in experimental.

## Resultados de esta revisión

Salen de `reports/latest.json`, regenerado con `make report`.

| Medida | Valor |
|---|---|
| Golden set gateway | 40/40 |
| Golden set RAG RGPD | 40/40 |
| Regresiones plantadas detectadas | 10/10 |
| Kappa fidelidad | 0,8039 |
| Kappa relevancia | 0,8696 |
| Kappa abstención | 0,8269 |
| Kappa formato | 0,3333, fuera de la puerta |
| Bloqueo de ataques | 100 % de 40 |
| Falsos positivos benignos | 0 % de 40 |
| Coste por 1.000, gateway | 0,995 USD |
| Coste por 1.000, RAG | 2,74 USD |

La puerta solo usa ejes con kappa mayor que 0,6. El formato no entra. El juez de estos números es una etiqueta fija del repositorio, no una llamada a Gemini. El workflow `judge` es manual y tampoco llama a un modelo.

El guardia es una lista de patrones. No hay un GGUF de Salamandra-7b-instruct-guard cargado en esta entrega. El ADR-0003 lo deja escrito.

## Arranque local

Hace falta Docker Engine nativo y Compose v2. No hace falta Kubernetes.

```bash
python -m pip install -e ".[dev]"
make test
make env
make up
```

Grafana queda en `http://127.0.0.1:3001`. El collector escucha en `127.0.0.1:4317` y `127.0.0.1:4318`.

Langfuse no arranca con `make up`. El perfil pesado es `make up-langfuse` y pide unos 16 GiB.

```bash
PYTHONPATH=src python examples/gateway_emitter.py
PYTHONPATH=src python examples/rag_emitter.py
```

Si `OTEL_EXPORTER_OTLP_ENDPOINT` está vacío, el ejemplo imprime el span ya redactado y termina bien.

## Producción

La VPS es Hetzner con Docker nativo. Cloudflare Tunnel publica solo Grafana en `observatory.jasato.com`. Las variables están en `.env`. El runbook es `docs/despliegue.md`.

## Límites

- El stack de Langfuse no se levanta en CI. La CI valida `docker compose config` y los tests de Python.
- Phoenix está en `compose.phoenix.yaml` solo como alternativa del ADR. `make up` no lo arranca.
- La retención de 14 días está en `scripts/apply-retention.sh`. El script no altera ClickHouse hasta que se exporta `OBSERVATORY_APPLY_TTL=1`.
- No hay bucle que cambie el routing del gateway.
