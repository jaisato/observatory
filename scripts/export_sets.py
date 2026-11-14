"""Escribe los JSONL que el repositorio versiona."""

import json
from pathlib import Path

from observatory.fixtures import gateway_items, judge_items, planted_cases, rag_items, redteam_items

ROOT = Path(__file__).resolve().parents[1]


def dump(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")


def main() -> None:
    dump(ROOT / "evals" / "gateway" / "golden_set.jsonl", gateway_items())
    dump(ROOT / "evals" / "gdpr-rag" / "golden_set.jsonl", rag_items())
    dump(ROOT / "evals" / "judge" / "labels.jsonl", judge_items())
    dump(ROOT / "redteam" / "corpus-ca-es.jsonl", redteam_items())
    planted = ROOT / "evals" / "planted"
    planted.mkdir(parents=True, exist_ok=True)
    for case in planted_cases():
        (planted / f"{case['case_id']}.json").write_text(
            json.dumps(case, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
