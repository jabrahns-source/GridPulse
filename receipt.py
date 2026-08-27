#!/usr/bin/env python3
"""
GridPulse deterministic Scope-2 receipt.

Penalty clock is a pure function of intensity vs locked thresholds.
No wall clock in the hash path. Timestamp is an explicit input.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass

SCOPE2_YELLOW_TCO2E = 1_000
SCOPE2_BLACK_TCO2E = 10_000
PENALTY_PER_T_CENTS = 15  # $0.15 / tCO2e over yellow, integer cents


@dataclass(frozen=True)
class Scope2Receipt:
    facility_id: str
    interval: str
    scope2_tco2e: int
    gate: str
    penalty_cents: int
    timestamp: str
    receipt_hash: str


def classify(scope2_tco2e: int) -> str:
    if scope2_tco2e >= SCOPE2_BLACK_TCO2E:
        return "BLACK"
    if scope2_tco2e >= SCOPE2_YELLOW_TCO2E:
        return "YELLOW"
    return "GREEN"


def penalty_cents(scope2_tco2e: int) -> int:
    over = max(0, scope2_tco2e - SCOPE2_YELLOW_TCO2E)
    return over * PENALTY_PER_T_CENTS


def seal(
    facility_id: str,
    interval: str,
    scope2_tco2e: int,
    timestamp: str,
) -> Scope2Receipt:
    if scope2_tco2e < 0:
        raise ValueError("scope2_tco2e must be >= 0")
    gate = classify(scope2_tco2e)
    cents = penalty_cents(scope2_tco2e)
    payload = {
        "facility_id": facility_id,
        "interval": interval,
        "scope2_tco2e": scope2_tco2e,
        "gate": gate,
        "penalty_cents": cents,
        "timestamp": timestamp,
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    return Scope2Receipt(receipt_hash=digest, **payload)


def demo() -> None:
    r = seal("CAISO-DEMO-01", "2026-Q2", 2_400, "2026-07-01T00:00:00Z")
    print(json.dumps(asdict(r), indent=2))


if __name__ == "__main__":
    demo()
