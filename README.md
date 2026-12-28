# barbell-ev

![Version](https://img.shields.io/badge/version-0.1.1-blue.svg) [![CI](https://github.com/skupriienko/barbell-ev/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/barbell-ev/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg)


`barbell-ev` is a deterministic, zero-runtime-dependency local verification engine with CLI and stdio MCP interfaces.

## The Problem: Fragile Middle-Ground Commitments

Capital, engineering time, and personal bets frequently cluster in fragile middle-ground commitments with unpriced downside. `barbell-ev` enforces Taleb 90/10 barbell allocation, Pascal life-hour expected-value gates, loss-aversion milestone escrow validation, and hard-scarcity knapsack budgeting.

## Installation

```bash
pip install -e . --no-build-isolation --no-deps
```

## Quickstart

### Python API (`examples/quickstart.py`)

```python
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
    assert barbell.is_barbell_valid is True

    wager = evaluate_pascal_wager(
        prob_upside=0.3, upside_value=5000.0, downside_cost=200.0, life_hours=5.0, hourly_rate=50.0
    )
    assert wager.asymmetry_ratio > 2.0

    scarcity = solve_scarcity_budget(
        budget=10,
        items=[
            ScarcityItem(name="core-fix", cost=6, value=90.0, mandatory=True),
            ScarcityItem(name="nice-to-have", cost=6, value=20.0, mandatory=False),
        ],
    )
    assert scarcity.feasible is True and "core-fix" in scarcity.selected_items

    escrow = verify_stake_escrow(
        {
            "participant_id": "alice",
            "forfeit_recipient": "charity",
            "stake_amount": 100.0,
            "loss_aversion_multiplier": 2.0,
            "milestones": [{"id": "m1", "deadline_days": 7, "weight": 1.0}],
        }
    )
    assert escrow.valid is True
    print("barbell-ev quickstart passed:", barbell.convexity_score, wager.decision)


if __name__ == "__main__":
    main()
```

Run the verified example:

```bash
python examples/quickstart.py
```

### CLI

```bash
barbell-ev --help
```

Available subcommands: `barbell`, `pascal-wager`, `verify-stake`, `solve-scarcity`, `selftest`, `version`

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "barbell-ev": {
      "command": "barbell-ev-mcp",
      "args": []
    }
  }
}
```

## Technical Architecture & Specialist Reference

Full technical specification: [docs/spec.md](docs/spec.md)

- `barbell.py` — Taleb 90/10 barbell allocator (`evaluate_barbell`).
- `pascal.py` — Pascal life-hour EV wager gate (`evaluate_pascal_wager`).
- `stake.py` — Loss-aversion milestone escrow verifier (`verify_stake_escrow`).
- `scarcity.py` — Hard scarcity 0/1 knapsack budget solver (`solve_scarcity_budget`).

### Verification

```bash
pytest -q
```

## Competitive Comparison Matrix

| Capability | `barbell-ev` | `Riskfolio-Lib` | `PyPortfolioOpt` | `Google OR-Tools` | `PuLP` / `scipy.milp` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Zero External Runtime Deps | Yes (`stdlib`) | No (CVXPY) | No (CVXPY) | No (C++ bind) | No (CBC/HiGHS) |
| Taleb 90/10 Barbell Check | Yes (`barbell.py`) | Custom bounds | Custom bounds | No | No |
| Pascal Life-Hour EV Gate | Yes (`pascal.py`) | No | No | No | No |
| Loss-Aversion Escrow Verifier | Yes (`stake.py`) | No | No | No | No |
| 0/1 Knapsack Scarcity Solver | Yes (`scarcity.py`) | No | Discrete alloc | Yes (SCIP) | Yes (CBC/HiGHS) |
| Built-In Stdio MCP Server | Yes (`barbell-ev-mcp`) | No | No | No | No |


## When NOT to Use

Do not use `barbell-ev` as regulated financial advice or for high-frequency portfolio optimization.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under **Apache-2.0**. See [LICENSE](LICENSE) for details.
