"""#267 Antifragile Wallet: Taleb 90/10 barbell allocator & hormetic stress test."""

from __future__ import annotations

from .models import BarbellReport


def evaluate_barbell(
    total: float,
    safe: float,
    risky: float,
    *,
    min_safe_ratio: float = 0.85,
    max_risky_ratio: float = 0.15,
) -> BarbellReport:
    """Validate 90/10 barbell allocation and compute hormetic shock convexity."""
    if total <= 0:
        raise ValueError("total must be positive")
    if safe < 0 or risky < 0:
        raise ValueError("safe and risky allocations must be non-negative")
    if safe + risky > total + 1e-9:
        raise ValueError("safe + risky cannot exceed total")

    fragile_middle = max(0.0, round(total - safe - risky, 6))
    safe_ratio = round(safe / total, 6)
    risky_ratio = round(risky / total, 6)

    is_valid = (
        fragile_middle <= 1e-6
        and safe_ratio >= min_safe_ratio
        and risky_ratio <= max_risky_ratio
    )

    # Hormetic stress simulation: safe leg preserves 98% under crash,
    # risky leg has capped -100% downside but convex 5x upside on +100% shock.
    shocks = {
        "crash_minus_50pct": round(safe * 0.99 + risky * 0.0 - total, 4),
        "dip_minus_20pct": round(safe * 1.0 + risky * 0.5 - total, 4),
        "boom_plus_100pct": round(safe * 1.02 + risky * 4.0 - total, 4),
        "tail_plus_300pct": round(safe * 1.03 + risky * 10.0 - total, 4),
    }
    upside = shocks["boom_plus_100pct"] + shocks["tail_plus_300pct"]
    downside = abs(shocks["crash_minus_50pct"] + shocks["dip_minus_20pct"])
    convexity_score = round((upside - downside) / total, 4)

    return BarbellReport(
        total=total,
        safe=safe,
        risky=risky,
        fragile_middle=fragile_middle,
        safe_ratio=safe_ratio,
        risky_ratio=risky_ratio,
        is_barbell_valid=is_valid,
        convexity_score=convexity_score,
        stress_outcomes=shocks,
    )
