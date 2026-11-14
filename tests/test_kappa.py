from observatory.fixtures import judge_items
from observatory.kappa import gated_axes, kappa_by_axis


def test_judge_gate_ignores_axes_at_or_below_kappa():
    scores = kappa_by_axis(judge_items())
    assert len(judge_items()) == 60
    kept = gated_axes(scores)
    assert "format" not in kept
    assert {"fidelity", "relevance", "abstention"} <= set(kept)
    assert scores["format"] <= 0.6
    for axis in kept:
        assert scores[axis] > 0.6
