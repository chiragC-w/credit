import numpy as np
import pytest

from src.quantum.feature_maps import kernel, memory_bytes_per_state, qiskit_states, states


@pytest.mark.parametrize("map_name", ["angle", "zz_linear", "zz_full", "zz_default"])
def test_fast_states_match_qiskit(map_name):
    X = np.random.default_rng(42).normal(0, 0.25, (3, 4))
    a, b = states(X, map_name=map_name), qiskit_states(X, map_name=map_name)
    assert np.min(np.abs(np.sum(a.conj() * b, axis=1)) ** 2) > 0.999999


def test_kernel_is_psd_and_normalized():
    X = np.random.default_rng(42).normal(size=(10, 4))
    K = kernel(X, chunk_rows=3)
    assert np.allclose(K, K.T)
    assert np.allclose(np.diag(K), 1)
    assert np.linalg.eigvalsh(K).min() > -1e-8
    assert memory_bytes_per_state(8) == 4096
    assert memory_bytes_per_state(20) == 16777216


def test_qml_fidelity_cross_check():
    pytest.importorskip("qiskit_machine_learning")
    from qiskit_machine_learning.kernels import FidelityQuantumKernel
    from src.quantum.feature_maps import circuit
    X = np.random.default_rng(42).normal(0, 0.2, (3, 3))
    reference = FidelityQuantumKernel(feature_map=circuit(3)).evaluate(X)
    assert np.allclose(kernel(X), reference, atol=1e-6)
