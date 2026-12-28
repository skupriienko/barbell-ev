"""Quickstart example for barbell-ev."""

from barbell_ev import (
    ScarcityItem,
    evaluate_barbell,
    evaluate_pascal_wager,
    solve_scarcity_budget,
    verify_stake_escrow,
)


def main() -> None:
    barbell = evaluate_barbell(total=100.0, safe=90.0, risky=10.0)
    assert barbell.is_barbell_valid is True  # noqa: S101

    wager = evaluate_pascal_wager(
        prob_upside=0.3, upside_value=5000.0, downside_cost=200.0, life_hours=5.0, hourly_rate=50.0
    )  # noqa: E501
    assert wager.asymmetry_ratio > 2.0  # noqa: S101

    scarcity = solve_scarcity_budget(
        budget=10,
        items=[
            ScarcityItem(name="core-fix", cost=6, value=90.0, mandatory=True),
            ScarcityItem(name="nice-to-have", cost=6, value=20.0, mandatory=False),
        ],
    )
    assert scarcity.feasible is True and "core-fix" in scarcity.selected_items  # noqa: S101

    escrow = verify_stake_escrow(
        {
            "participant_id": "alice",
            "forfeit_recipient": "charity",
            "stake_amount": 100.0,
            "loss_aversion_multiplier": 2.0,
            "milestones": [{"id": "m1", "deadline_days": 7, "weight": 1.0}],
        }
    )
    assert escrow.valid is True  # noqa: S101
    print("barbell-ev quickstart passed:", barbell.convexity_score, wager.decision)


if __name__ == "__main__":
    main()
