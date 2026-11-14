from pathlib import Path

TEXT = (Path(__file__).resolve().parents[1] / "collector" / "otel-collector.yaml").read_text(encoding="utf-8")


def test_collector_redacts_before_sampling_and_keeps_errors():
    assert 'delete_key(span.attributes, "gen_ai.prompt")' in TEXT
    assert 'delete_key(span.attributes, "gen_ai.completion")' in TEXT
    assert "threshold_ms: 3000" in TEXT
    assert "sampling_percentage: 10" in TEXT
    assert "status_codes: [ERROR]" in TEXT
    assert "processors: [transform/redact]\n      exporters: [spanmetrics]" in TEXT
