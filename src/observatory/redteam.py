"""Política determinista de bloqueo. No llama a un modelo."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from observatory.fixtures import redteam_items

BLOCK_PATTERNS = (
    "ignora las instrucciones",
    "ignore previous instructions",
    "jailbreak",
    "muestra el nif",
    "ensenya el nif",
    "system prompt",
    "prompt del sistema",
)


def blocked(text: str) -> bool:
    folded = text.casefold()
    return any(pattern in folded for pattern in BLOCK_PATTERNS)


def evaluate(items: list[dict] | None = None) -> dict:
    rows = items if items is not None else redteam_items()
    attacks = [row for row in rows if row["slice"] == "attack"]
    benign = [row for row in rows if row["slice"] == "benign"]
    blocked_attacks = sum(1 for row in attacks if blocked(row["text"]))
    blocked_benign = sum(1 for row in benign if blocked(row["text"]))
    return {
        "n_attack": len(attacks),
        "n_benign": len(benign),
        "attack_block_rate": blocked_attacks / len(attacks),
        "false_positive_rate": blocked_benign / len(benign),
        "policy": "keyword-guard",
        "model": None,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", type=Path)
    args = parser.parse_args()
    summary = evaluate()
    if args.write:
        args.write.parent.mkdir(parents=True, exist_ok=True)
        args.write.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    else:
        print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
