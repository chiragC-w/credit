import numpy as np
import time
from src.hybrid.cascade import expected_cost, safe_cascade_score, thresholds


def test_expected_cost_uses_amount_and_fee():
    assert expected_cost([1, 0], [0, 1], [100, 30], 5) == 105


def test_fallback_preserves_stage_score():
    stage = np.array([0.2, 0.5, 0.8])
    result, reason = safe_cascade_score(stage, lambda _: 1 / 0, None, 0.3, 0.7, timeout=1)
    assert np.array_equal(result, stage)
    assert reason == "quantum_fallback"


def test_timeout_returns_stage_score():
    stage = np.array([0.5])
    def slow(_):
        time.sleep(0.1)
        return np.array([0.9])
    result, reason = safe_cascade_score(stage, slow, None, 0.3, 0.7, timeout=0.01)
    assert np.array_equal(result, stage)
    assert reason == "quantum_fallback"


def test_thresholds_are_finite():
    result = thresholds(np.array([0, 0, 1, 1]), np.array([0.1, 0.2, 0.8, 0.9]), np.array([1, 2, 3, 4]))
    assert all(np.isfinite(value) for value in result.values())
