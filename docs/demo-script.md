# Guion de demo (unos 4 minutos)

1. Enseña `make test`. La puerta marca 10 de 10 regresiones plantadas y el kappa de formato queda fuera.
2. Arranca `make up`. Abre Grafana en `http://127.0.0.1:3001` con el usuario de `.env`. El panel no muestra prompts.
3. Ejecuta `PYTHONPATH=src python examples/gateway_emitter.py`. El JSON no contiene el NIF `12345678Z` ni `gen_ai.prompt`.
4. Señala en `collector/otel-collector.yaml` que las métricas salen antes del tail sampling y que un error no entra en el 10 %.
5. Cierra con el informe `reports/latest.json`: coste por 1.000, bloqueo y falsos positivos. Di en voz alta que el guardia de esta entrega es una lista de patrones, no Salamandra.
