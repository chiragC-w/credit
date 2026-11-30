import numpy as np
from src.baselines.train import _score, fit_candidate, sample_fit_rows


def test_like_for_like_subsample_and_model_fit():
    rng = np.random.default_rng(42)
    X = rng.normal(size=(100, 12))
    y = np.array([0] * 80 + [1] * 20)
    rows = sample_fit_rows(y, 42, 4)
    assert np.sum(y[rows] == 1) == 20
    model = fit_candidate("logistic", {"C": 1}, X, y, 42, "like_for_like", ("pca", 4, 0.25))
    assert model["prepare"].fit_rows_ == len(rows)
    assert len(_score(model, X[:3])) == 3
