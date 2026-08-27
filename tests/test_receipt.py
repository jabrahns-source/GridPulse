import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from receipt import classify, penalty_cents, seal  # noqa: E402


def test_gates():
    assert classify(0) == "GREEN"
    assert classify(1_000) == "YELLOW"
    assert classify(10_000) == "BLACK"


def test_penalty_zero_under_yellow():
    assert penalty_cents(999) == 0
    assert penalty_cents(1_000) == 0
    assert penalty_cents(1_001) == 15


def test_hash_stable():
    a = seal("F1", "2026-Q1", 2400, "2026-04-01T00:00:00Z")
    b = seal("F1", "2026-Q1", 2400, "2026-04-01T00:00:00Z")
    assert a.receipt_hash == b.receipt_hash
    assert a.gate == "YELLOW"
