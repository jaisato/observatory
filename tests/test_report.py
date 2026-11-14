import json
from pathlib import Path

from observatory.report import build

REPORT = Path(__file__).resolve().parents[1] / "reports" / "latest.json"


def test_committed_report_matches_the_builder():
    assert json.loads(REPORT.read_text(encoding="utf-8")) == build()
