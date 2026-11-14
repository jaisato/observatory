"""Spans de ejemplo. El cuerpo del prompt no sale del proceso."""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request

from observatory.redact import redact_span


def gateway_span() -> dict:
    return {
        "name": "chat gemini-flash",
        "attributes": {
            "service.name": "llm-gateway",
            "gen_ai.operation.name": "chat",
            "gen_ai.request.model": "gemini-flash",
            "gen_ai.response.model": "gemini-flash",
            "gen_ai.usage.input_tokens": 120,
            "gen_ai.usage.output_tokens": 40,
            "observatory.cost.usd": 0.0004,
            "observatory.feature": "gateway",
            "observatory.route": "cheap",
            "observatory.cache_hit": False,
            "gen_ai.prompt": "El cliente tiene NIF 12345678Z. Resume la factura.",
            "gen_ai.completion": "Resumen listo.",
        },
        "events": [
            {
                "name": "gen_ai.content.prompt",
                "attributes": {"prompt": "NIF 12345678Z"},
            }
        ],
    }


def rag_span() -> dict:
    return {
        "name": "chat gemini-flash",
        "attributes": {
            "service.name": "agentic-rag-gdpr",
            "gen_ai.operation.name": "chat",
            "gen_ai.request.model": "gemini-flash",
            "gen_ai.usage.input_tokens": 800,
            "gen_ai.usage.output_tokens": 90,
            "observatory.cost.usd": 0.003,
            "observatory.feature": "gdpr-rag",
            "observatory.route": "strong",
            "retrieval.chunk_ids": "art-6,art-13",
            "retrieval.top_score": 0.82,
            "gen_ai.prompt": "Contexto: el titular 12345678Z pregunta por el acceso.",
            "gen_ai.completion": "El artículo 15 regula el acceso.",
        },
        "events": [],
    }


def emit(span: dict) -> dict:
    redacted = redact_span(span)
    endpoint = os.environ.get("OTEL_EXPORTER_OTLP_ENDPOINT", "").strip()
    if not endpoint:
        return redacted
    payload = json.dumps({"resourceSpans": [{"scopeSpans": [{"spans": [redacted]}]}]}).encode()
    request = urllib.request.Request(
        endpoint.rstrip("/") + "/v1/traces",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        urllib.request.urlopen(request, timeout=2).read()
    except (urllib.error.URLError, TimeoutError, OSError):
        return redacted
    return redacted
