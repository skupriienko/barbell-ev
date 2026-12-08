"""#152 Stake: Loss-aversion milestone escrow contract verifier."""

from __future__ import annotations

from typing import Any

from .models import StakeEscrowReport


def verify_stake_escrow(contract: dict[str, Any]) -> StakeEscrowReport:
    """Verify invariants of a loss-aversion milestone escrow contract."""
    violations: list[str] = []

    participant = contract.get("participant_id")
    forfeit_to = contract.get("forfeit_recipient")
    if not isinstance(participant, str) or not participant.strip():
        violations.append("participant_id must be a non-empty string")
    if not isinstance(forfeit_to, str) or not forfeit_to.strip():
        violations.append("forfeit_recipient must be a non-empty string")
    if (
        isinstance(participant, str)
        and isinstance(forfeit_to, str)
        and participant.strip()
        and participant.strip() == forfeit_to.strip()
    ):
        violations.append("forfeit_recipient must differ from participant_id")

    stake_raw = contract.get("stake_amount", 0)
    if isinstance(stake_raw, bool) or not isinstance(stake_raw, (int, float)) or stake_raw <= 0:
        violations.append("stake_amount must be a positive number")
        stake_amount = 0.0
    else:
        stake_amount = float(stake_raw)

    mult_raw = contract.get("loss_aversion_multiplier", 2.0)
    if isinstance(mult_raw, bool) or not isinstance(mult_raw, (int, float)) or mult_raw < 1.5:
        violations.append("loss_aversion_multiplier must be >= 1.5")
        multiplier = 0.0
    else:
        multiplier = float(mult_raw)

    milestones = contract.get("milestones")
    milestone_count = 0
    if not isinstance(milestones, list) or len(milestones) == 0:
        violations.append("milestones must be a non-empty list")
    else:
        milestone_count = len(milestones)
        total_weight = 0.0
        for idx, m in enumerate(milestones):
            if not isinstance(m, dict):
                violations.append(f"milestone[{idx}] must be an object")
                continue
            days = m.get("deadline_days")
            weight = m.get("weight")
            if isinstance(days, bool) or not isinstance(days, (int, float)) or days <= 0:
                violations.append(f"milestone[{idx}].deadline_days must be > 0")
            if isinstance(weight, bool) or not isinstance(weight, (int, float)) or weight <= 0:
                violations.append(f"milestone[{idx}].weight must be > 0")
            else:
                total_weight += float(weight)
        if abs(total_weight - 1.0) > 1e-5:
            violations.append(f"milestone weights must sum to 1.0 (got {total_weight:.6f})")

    return StakeEscrowReport(
        valid=len(violations) == 0,
        stake_amount=stake_amount,
        loss_aversion_multiplier=multiplier,
        effective_psychological_stake=round(stake_amount * multiplier, 4),
        milestone_count=milestone_count,
        violations=violations,
    )
