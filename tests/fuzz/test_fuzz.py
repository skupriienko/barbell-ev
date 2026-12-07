"""Fuzz tests for antifragile-barbell-pascal-ev."""

from __future__ import annotations

import json
import random

from antifragile_barbell_pascal_ev import solve_scarcity_budget, verify_stake_escrow
from antifragile_barbell_pascal_ev.mcp_server import MAX_PAYLOAD_BYTES, handle_raw_line


def test_fuzz_stake_arbitrary_dicts() -> None:
    rng = random.Random(55)
    for _ in range(25):
        payload = {
            "participant_id": rng.choice(["", "u1", 123]),
            "forfeit_recipient": rng.choice(["", "u1", "pool"]),
            "stake_amount": rng.choice([-10, 0, True, 50.0]),
            "milestones": rng.choice([[], ["bad"], [{"deadline_days": 1, "weight": 1.0}]]),
        }
        rep = verify_stake_escrow(payload)
        assert isinstance(rep.valid, bool)


def test_fuzz_scarcity_large_budget_greedy_path() -> None:
    rng = random.Random(88)
    items = [
        {"name": f"k{i}", "cost": rng.randint(10, 500), "value": rng.uniform(1.0, 200.0)}
        for i in range(40)
    ]
    rep = solve_scarcity_budget(25000, items)
    assert rep.feasible is True
    assert rep.used_budget <= 25000


def test_fuzz_mcp_malformed_and_oversized() -> None:
    for bad in ["", "{bad", json.dumps({"jsonrpc": "1.0", "id": 1, "method": "ping"})]:
        resp = handle_raw_line(bad)
        assert resp is not None
        assert "error" in resp

    big = "a" * (MAX_PAYLOAD_BYTES + 1)
    resp_big = handle_raw_line(big)
    assert resp_big is not None
    assert resp_big["error"]["code"] == -32600
