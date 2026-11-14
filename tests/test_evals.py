from observatory.eval_runner import evaluate
from observatory.fixtures import gateway_items, planted_cases, rag_items


def test_golden_sets_have_the_planned_size_and_pass():
    assert len(gateway_items()) == 40
    assert len(rag_items()) == 40
    summary = evaluate()
    assert summary["gateway"]["passed"] == 40
    assert summary["gdpr_rag"]["passed"] == 40
    assert summary["gateway"]["failed"] == []


def test_planted_regressions_trip_the_gate():
    assert len(planted_cases()) == 10
    summary = evaluate()
    assert summary["planted"]["detected"] >= 9
    assert summary["planted"]["missed"] == []
    assert summary["gate_passed"] is True
