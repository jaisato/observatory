import json

from observatory.redact import redact_span
from observatory.spans import emit, gateway_span, rag_span


def test_gateway_span_drops_prompt_and_nif():
    redacted = emit(gateway_span())
    blob = json.dumps(redacted)
    assert "12345678Z" not in blob
    assert "gen_ai.prompt" not in redacted["attributes"]
    assert "gen_ai.completion" not in redacted["attributes"]
    assert redacted["events"] == []
    assert redacted["attributes"]["service.name"] == "llm-gateway"
    assert redacted["attributes"]["gen_ai.request.model"] == "gemini-flash"
    assert redacted["attributes"]["gen_ai.usage.input_tokens"] == 120
    assert redacted["attributes"]["observatory.cost.usd"] == 0.0004


def test_rag_span_keeps_chunk_ids_without_context():
    redacted = redact_span(rag_span())
    blob = json.dumps(redacted)
    assert "12345678Z" not in blob
    assert "titular" not in blob
    assert redacted["attributes"]["retrieval.chunk_ids"] == "art-6,art-13"
    assert redacted["attributes"]["service.name"] == "agentic-rag-gdpr"


def test_iban_in_a_kept_attribute_is_masked():
    redacted = redact_span(
        {
            "attributes": {"observatory.feature": "ES9121000418450200051332"},
            "events": [],
        }
    )
    assert redacted["attributes"]["observatory.feature"] == "[redacted-iban]"
