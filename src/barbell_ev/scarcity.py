"""#149 Scarcity Principle: Hard resource/budget scarcity constraint solver."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from .models import ScarcityItem, ScarcityReport


def _parse_item(raw: ScarcityItem | dict[str, Any]) -> ScarcityItem:
    if isinstance(raw, ScarcityItem):
        return raw
    name = str(raw.get("name", ""))
    cost_raw = raw.get("cost", 0)
    val_raw = raw.get("value", 0.0)
    if isinstance(cost_raw, bool) or not isinstance(cost_raw, int) or cost_raw < 0:
        raise ValueError(f"Item '{name}' cost must be a non-negative integer")
    if isinstance(val_raw, bool) or not isinstance(val_raw, (int, float)) or val_raw < 0:
        raise ValueError(f"Item '{name}' value must be a non-negative number")
    return ScarcityItem(
        name=name,
        cost=cost_raw,
        value=float(val_raw),
        mandatory=bool(raw.get("mandatory", False)),
    )


def solve_scarcity_budget(
    budget: int,
    items: Sequence[ScarcityItem | dict[str, Any]],
) -> ScarcityReport:
    """Solve 0/1 knapsack under hard budget scarcity, honoring mandatory items."""
    if isinstance(budget, bool) or budget < 0:
        raise ValueError("budget must be a non-negative integer")

    parsed = [_parse_item(i) for i in items]
    mandatory = [i for i in parsed if i.mandatory]
    optional = [i for i in parsed if not i.mandatory]

    mandatory_cost = sum(i.cost for i in mandatory)
    if mandatory_cost > budget:
        return ScarcityReport(
            feasible=False,
            budget=budget,
            used_budget=0,
            remaining_budget=budget,
            total_value=0.0,
            selected_items=[],
            rejected_items=[i.name for i in parsed],
            reason=f"Mandatory items cost {mandatory_cost} exceeds budget {budget}",
        )

    rem_budget = budget - mandatory_cost
    chosen_opt: list[ScarcityItem] = []

    if rem_budget <= 10000 and len(optional) <= 200:
        # Exact 0/1 knapsack DP
        dp = [0.0] * (rem_budget + 1)
        keep: list[list[bool]] = [[False] * (rem_budget + 1) for _ in range(len(optional))]
        for idx, item in enumerate(optional):
            if item.cost > rem_budget:
                continue
            for w in range(rem_budget, item.cost - 1, -1):
                cand = dp[w - item.cost] + item.value
                if cand > dp[w]:
                    dp[w] = cand
                    keep[idx][w] = True
        w = rem_budget
        for idx in range(len(optional) - 1, -1, -1):
            if keep[idx][w]:
                chosen_opt.append(optional[idx])
                w -= optional[idx].cost
        chosen_opt.reverse()
    else:
        # Deterministic greedy fallback for large budgets
        ranked = sorted(
            optional,
            key=lambda i: (-(i.value / i.cost if i.cost > 0 else i.value * 1e6), i.name),
        )
        spent = 0
        for item in ranked:
            if spent + item.cost <= rem_budget:
                chosen_opt.append(item)
                spent += item.cost

    selected = mandatory + chosen_opt
    selected_names = [i.name for i in selected]
    selected_set = set(selected_names)
    rejected_names = [i.name for i in parsed if i.name not in selected_set]
    used = sum(i.cost for i in selected)
    total_val = round(sum(i.value for i in selected), 4)

    return ScarcityReport(
        feasible=True,
        budget=budget,
        used_budget=used,
        remaining_budget=budget - used,
        total_value=total_val,
        selected_items=selected_names,
        rejected_items=rejected_names,
        reason="ok",
    )
