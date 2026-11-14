"""Informe agregado sin prompts ni identificadores."""

from __future__ import annotations

import json
from pathlib import Path

from observatory.eval_runner import evaluate
from observatory.fixtures import judge_items
from observatory.kappa import gated_axes, kappa_by_axis
from observatory.redteam import evaluate as evaluate_redteam

ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "reports" / "latest.json"
PROM = ROOT / "reports" / "cost.prom"


def build() -> dict:
    scores = kappa_by_axis(judge_items())
    rounded = {axis: round(value, 4) for axis, value in scores.items()}
    return {
        "evals": evaluate(),
        "kappa": rounded,
        "gated_axes": gated_axes(scores),
        "redteam": evaluate_redteam(),
    }


def write_prometheus(summary: dict) -> None:
    costs = summary["evals"]["cost_per_1000"]
    lines = []
    for feature, value in costs.items():
        lines.append(f'observatory_cost_usd_per_1000{{feature="{feature}"}} {value}')
    PROM.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    summary = build()
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    write_prometheus(summary)
    print(REPORT)


if __name__ == "__main__":
    main()
