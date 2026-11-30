import numpy as np
from src.reduce.transform import make_reducer


def test_reducer_is_fit_on_supplied_training_rows_only():
    rng = np.random.default_rng(42)
    X = rng.normal(size=(50, 12))
    y = np.array([0] * 40 + [1] * 10)
    reducer = make_reducer("pca", 4, 0.25, 42).fit(X[:40], y[:40])
    assert reducer.fit_rows_ == 40
    assert reducer.transform(X[40:]).shape == (10, 4)
    assert np.max(np.abs(reducer.transform(X[40:]))) <= 0.75 + 1e-12
