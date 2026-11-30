"""Qiskit feature maps and a vectorized ideal-statevector kernel."""
from __future__ import annotations

from functools import lru_cache

import numpy as np


@lru_cache(maxsize=None)
def _basis(k: int):
    return ((np.arange(2**k)[:, None] >> np.arange(k)) & 1).astype(float)


def _hadamard_rows(v: np.ndarray, k: int):
    """Multiply each row by H^tensor-k using the equivalent butterfly."""
    v = v.copy()
    for qubit in range(k):
        block = v.reshape(len(v), -1, 2, 2**qubit)
        left = block[:, :, 0, :].copy()
        right = block[:, :, 1, :].copy()
        block[:, :, 0, :] = (left + right) / np.sqrt(2)
        block[:, :, 1, :] = (left - right) / np.sqrt(2)
    return v


def memory_bytes_per_state(k: int) -> int:
    return 16 * (2**k)


def states(X: np.ndarray, reps: int = 2, map_name: str = "zz_linear") -> np.ndarray:
    X = np.asarray(X, dtype=float)
    if X.ndim != 2:
        raise ValueError("X must be a two-dimensional matrix")
    n, k = X.shape
    bits = _basis(k)
    if map_name == "angle":
        # One RY(x_i) per qubit; bit index i corresponds to qubit i.
        factors = np.where(bits[None, :, :] == 1, np.sin(X[:, None, :] / 2), np.cos(X[:, None, :] / 2))
        return factors.prod(axis=2).astype(complex)
    if map_name not in {"zz_linear", "zz_full", "zz_default"}:
        raise ValueError(f"Unknown feature map {map_name}")
    phase = 2 * X @ bits.T
    pairs = [(i, i + 1) for i in range(k - 1)] if map_name != "zz_full" else [(i, j) for i in range(k) for j in range(i + 1, k)]
    for i, j in pairs:
        product = (np.pi - X[:, i]) * (np.pi - X[:, j]) if map_name == "zz_default" else X[:, i] * X[:, j]
        phase += 2 * np.outer(product, np.abs(bits[:, i] - bits[:, j]))
    psi = np.zeros((n, 2**k), dtype=complex)
    psi[:, 0] = 1
    factors = np.exp(1j * phase)
    for _ in range(reps):
        psi = _hadamard_rows(psi, k) * factors
    return psi


def kernel(A: np.ndarray, B: np.ndarray | None = None, *, reps: int = 2,
           map_name: str = "zz_linear", chunk_rows: int = 256) -> np.ndarray:
    A = np.asarray(A, dtype=float)
    B = A if B is None else np.asarray(B, dtype=float)
    if A.shape[1] != B.shape[1]:
        raise ValueError("Feature dimensions differ")
    out = np.empty((len(A), len(B)), dtype=float)
    for j in range(0, len(B), chunk_rows):
        right = states(B[j:j + chunk_rows], reps, map_name)
        for i in range(0, len(A), chunk_rows):
            left = states(A[i:i + chunk_rows], reps, map_name)
            out[i:i + chunk_rows, j:j + chunk_rows] = np.abs(left.conj() @ right.T) ** 2
    return out


def circuit(k: int, reps: int = 2, map_name: str = "zz_linear"):
    from qiskit.circuit.library import zz_feature_map
    if map_name == "angle":
        from qiskit.circuit import QuantumCircuit, ParameterVector
        xs = ParameterVector("x", k)
        qc = QuantumCircuit(k)
        for i, x in enumerate(xs):
            qc.ry(x, i)
        return qc
    if map_name == "zz_default":
        return zz_feature_map(k, reps=reps, entanglement="linear")
    if map_name not in {"zz_linear", "zz_full"}:
        raise ValueError(map_name)
    def data_map_func(x):
        return x[0] if len(x) == 1 else x[0] * x[1]
    return zz_feature_map(k, reps=reps, entanglement="linear" if map_name == "zz_linear" else "full", data_map_func=data_map_func)


def qiskit_states(X: np.ndarray, reps: int = 2, map_name: str = "zz_linear"):
    from qiskit.quantum_info import Statevector
    X = np.asarray(X, dtype=float)
    qc = circuit(X.shape[1], reps, map_name)
    return np.array([Statevector(qc.assign_parameters(row)).data for row in X])
