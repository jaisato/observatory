# ADR-0002: Convenciones GenAI estables y redacción por defecto

- Estado: aceptado
- Fecha: 2026-11-14

## Decisión

Los spans salen por OTLP. No se activa `OTEL_SEMCONV_STABILITY_OPT_IN=gen_ai_latest_experimental`. Las convenciones GenAI siguen en desarrollo y los nombres del draft se mueven.

Se conservan los atributos que las instrumentaciones ya emiten y que no son contenido: `gen_ai.request.model`, `gen_ai.response.model`, `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`, `service.name`.

El coste, la feature y la ruta van en el espacio `observatory.*`:

- `observatory.cost.usd`
- `observatory.feature`
- `observatory.route`

El nivel de captura de contenido es "no registrar". El collector borra `gen_ai.prompt`, `gen_ai.completion` y los mensajes de entrada y salida. La librería `observatory.redact` hace lo mismo antes de exportar y enmascara NIF, NIE e IBAN si aparecen en un atributo que sí se conserva.

## Consecuencias

Langfuse no recibe el texto del prompt ni de la respuesta. Un muestreo con contenido, si algún día hace falta para depurar, es otro cambio y no se publica.
