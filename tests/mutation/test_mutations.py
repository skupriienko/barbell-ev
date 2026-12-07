"""Mutation-sensitivity tests for antifragile-barbell-pascal-ev."""

from __future__ import annotations

import pytest

from antifragile_barbell_pascal_ev import (
    evaluate_barbell,
    evaluate_pascal_wager,
    solve_scarcity_budget,
    verify_stake_escrow,
)


def test_mutation_barbell_overflow_raises() -> None:
    with pytest.raises(ValueError, match="exceed"):
        evaluate_barbell(100.0, 90.0, 20.0)


def test_mutation_pascal_invalid_prob_raises() -> None:
    with pytest.raises(ValueError, match="prob_upside"):
        evaluate_pascal_wager(1.2, 100.0, 10.0, 1.0, 10.0)


def test_mutation_stake_low_multiplier_rejected() -> None:
    rep = verify_stake_escrow(
        {
            "participant_id": "a",
            "forfeit_recipient": "b",
            "stake_amount": 100.0,
            "loss_aversion_multiplier": 1.1,
            "milestones": [{"deadline_days": 3, "weight": 1.0}],
        }
    )
    assert rep.valid is False
    assert any("loss_aversion_multiplier" in v for v in rep.violations)


def test_mutation_scarcity_infeasible_mandatory() -> None:
    rep = solve_scarcity_budget(
        5,
        [{"name": "m1", "cost": 6, "value": 10.0, "mandatory": True}],
    )
    assert rep.feasible is False
    assert rep.selected_items == []
