import numpy as np
import pytest

from src.evaluate import final


def test_final_evaluator_refuses_without_freeze(tmp_path, monkeypatch):
    monkeypatch.setattr(final, "ROOT", tmp_path)
    monkeypatch.setattr(final, "config", lambda: {"paths": {"reports": "reports"}})
    with pytest.raises(RuntimeError, match="freeze marker"):
        final._verify_freeze(False)


def test_metrics_compute_from_scores():
    cfg = {"evaluation": {"fpr_limit": 0.1, "top_alerts": 2}, "cost": {"review_fee": 5}}
    measured = final._metrics(np.array([0, 0, 1, 1]), np.array([0.1, 0.2, 0.8, 0.9]),
                              0.5, np.array([1, 2, 10, 20]), cfg, 0.5)
    assert measured["confusion_matrix"] == [[2, 0], [0, 2]]
    assert measured["expected_cost"] == 0
