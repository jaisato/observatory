from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_spec_names_the_public_host():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "observatory.jasato.com" in readme
    assert "OpenTelemetry" in readme
