"""Quita cuerpos de prompt y respuesta, y enmascara identificadores."""

from __future__ import annotations

import re

DROP_KEYS = frozenset(
    {
        "gen_ai.input.messages",
        "gen_ai.output.messages",
        "gen_ai.prompt",
        "gen_ai.completion",
        "input.value",
        "output.value",
        "prompt",
        "response",
        "llm.input",
        "llm.output",
    }
)

DROP_EVENT_NAMES = frozenset(
    {
        "gen_ai.content.prompt",
        "gen_ai.content.completion",
        "gen_ai.client.inference.operation.details",
    }
)

_NIF = re.compile(r"\b\d{8}[A-Z]\b", re.IGNORECASE)
_NIE = re.compile(r"\b[XYZ]\d{7}[A-Z]\b", re.IGNORECASE)
_IBAN = re.compile(r"\bES\d{22}\b", re.IGNORECASE)


def scrub_text(value: str) -> str:
    value = _IBAN.sub("[redacted-iban]", value)
    value = _NIE.sub("[redacted-nie]", value)
    value = _NIF.sub("[redacted-nif]", value)
    return value


def _drop_key(key: str) -> bool:
    if key in DROP_KEYS:
        return True
    return key.endswith(".prompt") or key.endswith(".completion") or key.endswith(".messages")


def redact_attributes(attributes: dict | None) -> dict:
    cleaned: dict = {}
    for key, value in (attributes or {}).items():
        if _drop_key(str(key)):
            continue
        if isinstance(value, str):
            cleaned[key] = scrub_text(value)
        elif isinstance(value, dict):
            cleaned[key] = redact_attributes(value)
        else:
            cleaned[key] = value
    return cleaned


def redact_span(span: dict) -> dict:
    redacted = dict(span)
    redacted["attributes"] = redact_attributes(span.get("attributes"))
    events = []
    for event in span.get("events") or []:
        name = event.get("name")
        if name in DROP_EVENT_NAMES:
            continue
        kept = dict(event)
        kept["attributes"] = redact_attributes(event.get("attributes"))
        events.append(kept)
    redacted["events"] = events
    return redacted
