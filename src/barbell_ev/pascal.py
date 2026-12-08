"""#139 Pascal's Clock: Life-hour opportunity-cost & Pascal expected-value wager gate."""

from __future__ import annotations

import math

from .models import PascalWagerReport


def evaluate_pascal_wager(
    prob_upside: float,
    upside_value: float,
    downside_cost: float,
    life_hours: float,
    hourly_rate: float,
    *,
    min_asymmetry: float = 2.0,
) -> PascalWagerReport:
    """Evaluate an asymmetric wager accounting for life-hour opportunity cost."""
    if not (0.0 <= prob_upside <= 1.0):
        raise ValueError("prob_upside must be between 0.0 and 1.0")
    if upside_value < 0 or downside_cost < 0 or life_hours < 0 or hourly_rate < 0:
        raise ValueError("monetary and time parameters must be non-negative")

    opportunity_cost = round(life_hours * hourly_rate, 4)
    total_risk = round(downside_cost + opportunity_cost, 4)
    ev = round(prob_upside * upside_value - (1.0 - prob_upside) * total_risk, 4)

    if total_risk == 0:
        asymmetry = math.inf if upside_value > 0 else 0.0
    else:
        asymmetry = round(upside_value / total_risk, 4)

    life_hours_eq = round(total_risk / hourly_rate, 4) if hourly_rate > 0 else 0.0

    if ev > 0 and asymmetry >= min_asymmetry:
        decision = "ACCEPT"
    elif ev > 0:
        decision = "MARGINAL"
    else:
        decision = "REJECT"

    return PascalWagerReport(
        prob_upside=prob_upside,
        upside_value=upside_value,
        downside_cost=downside_cost,
        opportunity_cost=opportunity_cost,
        total_risk=total_risk,
        expected_value=ev,
        asymmetry_ratio=asymmetry,
        life_hours_equivalent=life_hours_eq,
        decision=decision,
    )
