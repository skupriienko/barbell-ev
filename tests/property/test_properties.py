"""Property-based invariant tests for antifragile-barbell-pascal-ev."""

from __future__ import annotations

import random

from antifragile_barbell_pascal_ev import (
    evaluate_barbell,
    evaluate_pascal_wager,
    solve_scarcity_budget,
)


def test_property_barbell_conservation() -> None:
    rng = random.Random(101)
    for _ in range(25):
        total = rng.uniform(100.0, 100000.0)
        safe = total * rng.uniform(0.0, 1.0)
        risky = (total - safe) * rng.uniform(0.0, 1.0)
        rep = evaluate_barbell(total, safe, risky)
        assert abs((rep.safe + rep.risky + rep.fragile_middle) - total) < 1e-4


def test_property_pascal_ev_monotone_in_prob() -> None:
    probs = [0.0, 0.1, 0.25, 0.5, 0.75, 1.0]
    evs = [evaluate_pascal_wager(p, 10000.0, 500.0, 5.0, 50.0).expected_value for p in probs]
    assert evs == sorted(evs)


def test_property_scarcity_never_exceeds_budget() -> None:
    rng = random.Random(77)
    for _ in range(20):
        budget = rng.randint(5, 50)
        items = [
            {"name": f"i{k}", "cost": rng.randint(1, 15), "value": rng.uniform(1.0, 30.0)}
            for k in range(10)
        ]
        rep = solve_scarcity_budget(budget, items)
        assert rep.used_budget <= budget
        assert rep.used_budget + rep.remaining_budget == budget
