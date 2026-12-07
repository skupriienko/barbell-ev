"""antifragile-barbell-pascal-ev public API."""

from __future__ import annotations

from .barbell import evaluate_barbell
from .models import (
    BarbellReport,
    PascalWagerReport,
    ScarcityItem,
    ScarcityReport,
    StakeEscrowReport,
)
from .pascal import evaluate_pascal_wager
from .scarcity import solve_scarcity_budget
from .stake import verify_stake_escrow

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "BarbellReport",
    "PascalWagerReport",
    "ScarcityItem",
    "ScarcityReport",
    "StakeEscrowReport",
    "evaluate_barbell",
    "evaluate_pascal_wager",
    "solve_scarcity_budget",
    "verify_stake_escrow",
]
