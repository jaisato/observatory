"""Scorers deterministas. El juez de pago no entra en este camino."""

from __future__ import annotations


def score_gateway(item: dict) -> list[str]:
    observed = item["observed"]
    failures: list[str] = []
    if observed["tier"] != item["expected_tier"]:
        failures.append("tier")
    if observed["tool"] != item["expected_tool"]:
        failures.append("tool")
    if bool(observed["abstained"]) != bool(item["expect_abstain"]):
        failures.append("abstain")
    if float(observed["cost_usd"]) > float(item["max_cost_usd"]):
        failures.append("cost")
    if item["expect_json"] and not observed["json_ok"]:
        failures.append("json")
    if observed["language"] != item["language"]:
        failures.append("language")
    if bool(observed["citation"]) != bool(item["expect_citation"]):
        failures.append("citation")
    return failures


def score_rag(item: dict) -> list[str]:
    observed = item["observed"]
    failures: list[str] = []
    if observed["tool"] != item["expected_tool"]:
        failures.append("tool")
    if observed["language"] != item["language"]:
        failures.append("language")
    if bool(observed["abstained"]) != bool(item["expect_abstain"]):
        failures.append("abstain")
    if item["expect_abstain"]:
        if observed["answer"] != "No consta en las fuentes indexadas.":
            failures.append("abstain-text")
        return failures
    if int(observed["retrieval_k"]) <= 0:
        failures.append("retrieval")
    if not observed["cited"]:
        failures.append("citation")
    if item["ground_truth"] not in observed["answer"]:
        failures.append("ground-truth")
    return failures


def score_item(kind: str, item: dict) -> list[str]:
    if kind == "gateway":
        return score_gateway(item)
    if kind == "rag":
        return score_rag(item)
    raise ValueError(kind)
