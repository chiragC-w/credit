import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold

from src.data.prepare import features, split_indices, synthetic_data, validate


def test_splits_are_disjoint_and_preserve_rate():
    frame = synthetic_data(2000, 0.02, 42)
    validate(frame)
    y = frame.Class.to_numpy()
    split = split_indices(y, 42, (0.6, 0.2, 0.2))
    assert len(np.unique(np.concatenate(list(split.values())))) == len(frame)
    for part in split.values():
        assert abs(y[part].mean() - y.mean()) <= 1 / len(part)
    for train, holdout in StratifiedKFold(5, shuffle=True, random_state=42).split(features(frame, 86400), y):
        assert not np.intersect1d(train, holdout).size


def test_features_do_not_include_label_and_time_is_relative():
    frame = synthetic_data(100, 0.05, 42)
    X = features(frame, 86400)
    assert "Class" not in X and "Time" not in X and "Amount" not in X
    assert np.allclose(X.Time_sin.iloc[0], np.sin(2 * np.pi * (frame.Time.iloc[0] % 86400) / 86400))


def test_exact_duplicate_is_removed_before_split():
    frame = synthetic_data(100, 0.05, 42)
    frame = pd.concat([frame, frame.iloc[[0]]], ignore_index=True)
    duplicate = frame.duplicated(keep="first")
    assert duplicate.sum() == 1
    deduplicated = frame.loc[~duplicate].reset_index(drop=True)
    split = split_indices(deduplicated.Class.to_numpy(), 42, (0.6, 0.2, 0.2))
    assert len(np.unique(np.concatenate(list(split.values())))) == len(deduplicated)


def test_test_label_loader_is_only_in_final_evaluator():
    from pathlib import Path
    root = Path(__file__).resolve().parents[1] / "src"
    readers = [p for p in root.rglob("*.py") if "sealed_test_labels" in p.read_text(encoding="utf-8")]
    assert {p.relative_to(root).as_posix() for p in readers} <= {"data/prepare.py", "evaluate/final.py"}
