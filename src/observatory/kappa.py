"""Cohen's kappa para etiquetas binarias."""

from __future__ import annotations


def cohen_kappa(human: list[int], judge: list[int]) -> float:
    if len(human) != len(judge) or not human:
        raise ValueError("las dos series tienen que tener la misma longitud")
    n = len(human)
    agree = sum(int(a == b) for a, b in zip(human, judge))
    observed = agree / n
    def rate(values: list[int], label: int) -> float:
        return sum(int(value == label) for value in values) / n
    expected = 0.0
    for label in (0, 1):
        expected += rate(human, label) * rate(judge, label)
    if expected == 1.0:
        return 1.0
    return (observed - expected) / (1.0 - expected)


def kappa_by_axis(items: list[dict], axes: tuple[str, ...] = ("fidelity", "relevance", "abstention", "format")) -> dict[str, float]:
    scores: dict[str, float] = {}
    for axis in axes:
        scores[axis] = cohen_kappa(
            [int(item["human"][axis]) for item in items],
            [int(item["judge"][axis]) for item in items],
        )
    return scores


def gated_axes(scores: dict[str, float], threshold: float = 0.6) -> list[str]:
    return [axis for axis, value in scores.items() if value > threshold]
