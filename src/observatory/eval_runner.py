"""Corre los golden sets y la puerta de regresiones plantadas."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from observatory.fixtures import gateway_items, planted_cases, rag_items
from observatory.scoring import score_item


def run_set(kind: str, items: list[dict]) -> dict:
    failed = []
    for item in items:
        failures = score_item(kind, item)
        if failures:
            failed.append({"id": item["id"], "failures": failures})
    return {"kind": kind, "n": len(items), "passed": len(items) - len(failed), "failed": failed}


def run_planted() -> dict:
    detected = []
    missed = []
    for case in planted_cases():
        failures = score_item(case["kind"], case)
        if failures:
            detected.append({"id": case["case_id"], "failures": failures})
        else:
            missed.append(case["case_id"])
    return {"detected": len(detected), "total": len(detected) + len(missed), "missed": missed}


def cost_per_thousand(kind: str, items: list[dict]) -> float:
    if kind == "gateway":
        total = sum(float(item["observed"]["cost_usd"]) for item in items)
    else:
        total = sum(0.003 if not item["expect_abstain"] else 0.0004 for item in items)
    return round(1000 * total / len(items), 6)


def evaluate() -> dict:
    gateway = gateway_items()
    rag = rag_items()
    planted = run_planted()
    return {
        "gateway": run_set("gateway", gateway),
        "gdpr_rag": run_set("rag", rag),
        "planted": planted,
        "gate_passed": planted["detected"] >= 9 and planted["total"] == 10,
        "cost_per_1000": {
            "gateway": cost_per_thousand("gateway", gateway),
            "gdpr_rag": cost_per_thousand("rag", rag),
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", type=Path)
    args = parser.parse_args()
    summary = evaluate()
    text = json.dumps(summary, indent=2) + "\n"
    if args.write:
        args.write.parent.mkdir(parents=True, exist_ok=True)
        args.write.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    if not summary["gate_passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
