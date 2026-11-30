from qiskit import transpile
from src.quantum.feature_maps import circuit


def test_primary_circuit_transpiles():
    compiled = transpile(circuit(8), basis_gates=["rz", "sx", "x", "cx"], optimization_level=1, seed_transpiler=42)
    assert compiled.num_qubits == 8
    assert compiled.depth() > 0
