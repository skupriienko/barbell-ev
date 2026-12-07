"""Unit tests for antifragile-barbell-pascal-ev."""

from __future__ import annotations

from antifragile_barbell_pascal_ev import (
    evaluate_barbell,
    evaluate_pascal_wager,
    solve_scarcity_budget,
    verify_stake_escrow,
)


def test_barbell_90_10_valid_and_convex() -> None:
    rep = evaluate_barbell(10000.0, 9000.0, 1000.0)
    assert rep.is_barbell_valid is True
    assert rep.fragile_middle == 0.0
    assert rep.convexity_score > 0.0


def test_barbell_middle_exposure_rejected() -> None:
    rep = evaluate_barbell(10000.0, 5000.0, 1000.0)
    assert rep.is_barbell_valid is False
    assert rep.fragile_middle == 4000.0


def test_pascal_wager_accept_and_reject() -> None:
    accept = evaluate_pascal_wager(0.2, 50000.0, 500.0, 10.0, 50.0)
    assert accept.decision == "ACCEPT"
    assert accept.expected_value > 0

    reject = evaluate_pascal_wager(0.01, 500.0, 1000.0, 20.0, 100.0)
    assert reject.decision == "REJECT"
    assert reject.expected_value < 0


def test_stake_escrow_valid_and_self_forfeit_rejected() -> None:
    ok = verify_stake_escrow(
        {
            "participant_id": "bob",
            "forfeit_recipient": "escrow_pool",
            "stake_amount": 200.0,
            "loss_aversion_multiplier": 2.0,
            "milestones": [
                {"deadline_days": 5, "weight": 0.4},
                {"deadline_days": 10, "weight": 0.6},
            ],
        }
    )
    assert ok.valid is True
    assert ok.effective_psychological_stake == 400.0

    bad = verify_stake_escrow(
        {
            "participant_id": "bob",
            "forfeit_recipient": "bob",
            "stake_amount": 200.0,
            "milestones": [{"deadline_days": 5, "weight": 0.5}],
        }
    )
    assert bad.valid is False
    assert len(bad.violations) >= 2


def test_scarcity_knapsack_exact_selection() -> None:
    rep = solve_scarcity_budget(
        10,
        [
            {"name": "core", "cost": 3, "value": 5.0, "mandatory": True},
            {"name": "a", "cost": 4, "value": 8.0},
            {"name": "b", "cost": 3, "value": 6.5},
            {"name": "c", "cost": 7, "value": 10.0},
        ],
    )
    assert rep.feasible is True
    assert set(rep.selected_items) == {"core", "a", "b"}
    assert rep.used_budget == 10
    assert rep.total_value == 19.5
