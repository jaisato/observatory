# Contrato de integración

Cualquier app del portfolio, y los proyectos P1 a P6, exportan OTLP al collector. Si el collector no está, la app responde igual.

## Variables

| Variable | Valor local | Efecto si está vacía |
|---|---|---|
| `OTEL_EXPORTER_OTLP_ENDPOINT` | `http://127.0.0.1:4318` | El proceso no exporta |
| `OTEL_SERVICE_NAME` | nombre de la app | — |
| `OTEL_SEMCONV_STABILITY_OPT_IN` | vacío | No se activan los nombres experimentales |

No pongas la clave de Langfuse en la app. El collector del perfil `langfuse` añade `Authorization` con `LANGFUSE_OTLP_AUTH`.

## Atributos que sí viajan

- `service.name`
- `gen_ai.request.model` y `gen_ai.response.model`
- `gen_ai.usage.input_tokens` y `gen_ai.usage.output_tokens`
- `observatory.cost.usd` (número, dólares de esa petición)
- `observatory.feature` (`gateway`, `gdpr-rag`, …)
- `observatory.route` (`cheap` o `strong`)
- Identificadores de chunk y puntuación de retrieval, nunca el texto del chunk

## Atributos que no viajan

`gen_ai.prompt`, `gen_ai.completion`, `gen_ai.input.messages`, `gen_ai.output.messages`, eventos `gen_ai.content.prompt` y `gen_ai.content.completion`.

Pasa el mapa por `observatory.redact.redact_span` antes de exportar. El collector repite el borrado.

## Ejemplos de este repo

```bash
PYTHONPATH=src python examples/gateway_emitter.py
PYTHONPATH=src python examples/rag_emitter.py
```

Los dos imprimen el span ya redactado. Con el endpoint definido intentan un POST y, si el collector no acepta el cuerpo o está caído, terminan igual con código 0.
