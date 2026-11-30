import pytest
from pydantic import ValidationError
from src.serve.api import Transaction, health


def test_health():
    assert health() == {"status": "ok"}


def test_schema_rejects_short_vectors():
    with pytest.raises(ValidationError):
        Transaction(Time=0, Amount=1, V=[0.0])
