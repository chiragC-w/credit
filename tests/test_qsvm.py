import numpy as np
from sklearn.svm import SVC
from src.hybrid.qsvm import quadratic_matrix, quadratic_scores
from src.quantum.feature_maps import states


def test_quadratic_form_matches_precomputed_svc():
    X = np.random.default_rng(42).normal(0, 0.25, (20, 4))
    y = np.array([0, 1] * 10)
    psi = states(X)
    K = np.abs(psi.conj() @ psi.T) ** 2
    svc = SVC(kernel="precomputed", C=1).fit(K, y)
    model = {"M": quadratic_matrix(svc, psi), "intercept": svc.intercept_[0], "reps": 2, "map_name": "zz_linear"}
    assert np.allclose(quadratic_scores(X, model), svc.decision_function(K), atol=1e-8)
