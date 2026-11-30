from src.common import set_all_seeds


def test_reproducible_numpy():
    import numpy as np
    set_all_seeds(42)
    first = np.random.random(3)
    set_all_seeds(42)
    assert np.array_equal(first, np.random.random(3))
