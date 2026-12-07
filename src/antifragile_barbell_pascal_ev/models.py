"""Typed data models for antifragile-barbell-pascal-ev."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class BarbellReport:
    """Result of Taleb 90/10 barbell allocation and hormetic stress test."""

    total: float
    safe: float
    risky: float
    fragile_middle: float
    safe_ratio: float
    risky_ratio: float
    is_barbell_valid: bool
    convexity_score: float
    stress_outcomes: dict[str, float]

    def to_dict(self) -> dict[str, Any]:
        return {
            "total": self.total,
            "safe": self.safe,
            "risky": self.risky,
            "fragile_middle": self.fragile_middle,
            "safe_ratio": self.safe_ratio,
            "risky_ratio": self.risky_ratio,
            "is_barbell_valid": self.is_barbell_valid,
            "convexity_score": self.convexity_score,
            "stress_outcomes": dict(self.stress_outcomes),
        }


@dataclass(frozen=True, slots=True)
class PascalWagerReport:
    """Result of Pascal's Clock life-hour opportunity-cost & EV wager gate."""

    prob_upside: float
    upside_value: float
    downside_cost: float
    opportunity_cost: float
    total_risk: float
    expected_value: float
    asymmetry_ratio: float
    life_hours_equivalent: float
    decision: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "prob_upside": self.prob_upside,
            "upside_value": self.upside_value,
            "downside_cost": self.downside_cost,
            "opportunity_cost": self.opportunity_cost,
            "total_risk": self.total_risk,
            "expected_value": self.expected_value,
            "asymmetry_ratio": self.asymmetry_ratio,
            "life_hours_equivalent": self.life_hours_equivalent,
            "decision": self.decision,
        }


@dataclass(frozen=True, slots=True)
class StakeEscrowReport:
    """Verification report for loss-aversion milestone escrow contract."""

    valid: bool
    stake_amount: float
    loss_aversion_multiplier: float
    effective_psychological_stake: float
    milestone_count: int
    violations: list[str]

    def to_dict(self) -> dict[str, Any]:
        return {
            "valid": self.valid,
            "stake_amount": self.stake_amount,
            "loss_aversion_multiplier": self.loss_aversion_multiplier,
            "effective_psychological_stake": self.effective_psychological_stake,
            "milestone_count": self.milestone_count,
            "violations": list(self.violations),
        }


@dataclass(frozen=True, slots=True)
class ScarcityItem:
    """Resource-constrained candidate item."""

    name: str
    cost: int
    value: float
    mandatory: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "cost": self.cost,
            "value": self.value,
            "mandatory": self.mandatory,
        }


@dataclass(frozen=True, slots=True)
class ScarcityReport:
    """Result of hard scarcity budget optimization."""

    feasible: bool
    budget: int
    used_budget: int
    remaining_budget: int
    total_value: float
    selected_items: list[str]
    rejected_items: list[str]
    reason: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "feasible": self.feasible,
            "budget": self.budget,
            "used_budget": self.used_budget,
            "remaining_budget": self.remaining_budget,
            "total_value": self.total_value,
            "selected_items": list(self.selected_items),
            "rejected_items": list(self.rejected_items),
            "reason": self.reason,
        }
