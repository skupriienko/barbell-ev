# Architecture — `barbell-ev` (`v0.1.1`)

`barbell-ev` is a deterministic, zero-runtime-dependency Python `3.11+` decision-allocation engine enforcing **Taleb 90/10 barbell allocation**, **Pascal life-hour expected-value gates**, **loss-aversion milestone escrow validation**, and **hard-scarcity 0/1 knapsack budgeting**. It exposes a Python SDK, a 6-subcommand CLI (`barbell-ev`), and a stdio JSON-RPC 2.0 MCP server (`barbell-ev-mcp`).

## Four-Pillar Allocation Pipeline

```text
  Allocation / Wager / Escrow / Scarcity-Budget Payload
                            |
                            v
  +-------------------------------------------------------------------+
  |  src/barbell_ev/ (Zero-Dependency Python 3.11+ Stdlib Core)       |
  |  barbell.py   -> evaluate_barbell()     (Taleb 90/10 + convexity) |
  |  pascal.py    -> evaluate_pascal_wager() (life-hour EV + ratio)   |
  |  stake.py     -> verify_stake_escrow()  (loss-aversion escrow)    |
  |  scarcity.py  -> solve_scarcity_budget() (0/1 knapsack + req'd)   |
  +-------------------------------------------------------------------+
                            |
                            v
  +-------------------------------------------------------------------+
  |  cli.py (barbell | pascal-wager | verify-stake | solve-scarcity)  |
  |  barbell-ev-mcp (stdio JSON-RPC 2.0)                              |
  +-------------------------------------------------------------------+
```

## Module Breakdown (`src/barbell_ev/`)

| Module | Primary Symbols | Responsibility |
| :--- | :--- | :--- |
| `barbell.py` | `evaluate_barbell()` | Validates bimodal Taleb 90/10 allocation (`total`, `safe`, `risky`) and computes `convexity_score` & `is_barbell_valid` |
| `pascal.py` | `evaluate_pascal_wager()` | Evaluates expected value adjusted for `life_hours * hourly_rate`, returning `asymmetry_ratio` and `decision` |
| `stake.py` | `verify_stake_escrow()` | Verifies commitment-contract escrows (`participant_id`, `forfeit_recipient`, `stake_amount`, `loss_aversion_multiplier`, `milestones`) |
| `scarcity.py` | `ScarcityItem`, `solve_scarcity_budget()` | Solves hard-scarcity 0/1 knapsack budgets with mandatory-item constraints, returning `feasible` and `selected_items` |
| `cli.py` | `barbell`, `pascal-wager`, `verify-stake`, `solve-scarcity`, `selftest`, `version` | Scriptable CLI interface with deterministic exit codes |
| `mcp_server.py` | `barbell-ev-mcp` | Stdio JSON-RPC 2.0 MCP server for agentic budget and bet verification |

## Core Verification Semantics

### 1. Taleb 90/10 Barbell Allocator (`barbell.py`)
Separates capital or engineering time into an ultra-safe capital-preservation bucket and a bounded, high-convexity upside bucket, flagging fragile middle-ground commitments. For example, `evaluate_barbell(total=100.0, safe=90.0, risky=10.0)` returns `is_barbell_valid is True` with a computed `convexity_score`.

### 2. Pascal Life-Hour EV Gate (`pascal.py`)
Prices human time explicitly alongside monetary downside (`life_hours * hourly_rate`). `evaluate_pascal_wager(prob_upside=0.3, upside_value=5000.0, downside_cost=200.0, life_hours=5.0, hourly_rate=50.0)` verifies `asymmetry_ratio > 2.0` before issuing an accept decision.

### 3. Loss-Aversion Milestone Escrow (`stake.py`)
Validates behavioral commitment contracts by checking recipient independence, positive stake sizing, `loss_aversion_multiplier`, and normalized milestone weights (`deadline_days`, `weight`).

### 4. Hard-Scarcity 0/1 Knapsack Solver (`scarcity.py`)
Selects optimal subsets of `ScarcityItem(name, cost, value, mandatory)` within a strict integer/numeric `budget` while guaranteeing all `mandatory=True` items are included when feasible.

## Failure Modes & Effects Analysis (AIAG-VDA FMEA)

| ID | Failure Mode | Effect | S | O | D | AP | Mitigation |
| :--- | :--- | :--- | :-: | :-: | :-: | :-: | :--- |
| BE-01 | Mandatory items exceed total budget | Infeasible schedule silently accepted | 8 | 4 | 2 | High | `solve_scarcity_budget()` returns `feasible=False` explicitly |
| BE-02 | Self-forfeit recipient in escrow contract | Commitment contract loses teeth | 7 | 4 | 2 | Med | `verify_stake_escrow()` validates `forfeit_recipient` |
| BE-03 | Unpriced human time in EV wager | False-positive low-ROI bet | 7 | 5 | 2 | Med | `evaluate_pascal_wager()` requires `life_hours` & `hourly_rate` |
| BE-04 | Used for regulated financial trading | Portfolio loss / compliance risk | 9 | 2 | 2 | High | Explicit non-goal documented in README & ARCHITECTURE |
| BE-05 | Large knapsack (`N >> 1000` items) | Slow pure-Python DP / search | 6 | 3 | 2 | Low | Recommend `OR-Tools` / `scipy.optimize.milp` for huge `N` |
| BE-06 | `safe + risky != total` input | Skewed convexity ratio | 8 | 3 | 2 | Med | Strict input conservation check in `evaluate_barbell()` |

## Operational Runbook

```bash
# Editable install (zero external runtime deps)
pip install -e . --no-build-isolation --no-deps

# Run bundled quickstart verification script
python examples/quickstart.py

# Run test suite
pytest -q

# Inspect CLI subcommands
barbell-ev --help
```

## Explicit Architectural Non-Goals

- **Not Regulated Financial Advice:** Provides deterministic allocation and EV heuristics, not licensed investment advice.
- **Not a High-Frequency Portfolio Optimizer:** Does not ingest tick data, covariance matrices, or execute brokerage orders; use **`Riskfolio-Lib`** or **`PyPortfolioOpt`** for multi-asset market portfolios.
- **Not a Massive-Scale MILP Solver:** For thousands of constrained budget items, use **`Google OR-Tools`** (SCIP) or **`scipy.optimize.milp`** (HiGHS).

## Packaging & Security Posture

- Python `3.11+` with **zero third-party runtime dependencies**.
- Apache-2.0 licensed (`LICENSE`).
- Zero outbound network calls; completely stateless local verification.

## Example Invocation

```python
from barbell_ev import ScarcityItem, evaluate_barbell, solve_scarcity_budget

barbell = evaluate_barbell(total=100.0, safe=90.0, risky=10.0)
assert barbell.is_barbell_valid is True

scarcity = solve_scarcity_budget(
    budget=10,
    items=[
        ScarcityItem(name="core-fix", cost=6, value=90.0, mandatory=True),
        ScarcityItem(name="nice-to-have", cost=6, value=20.0, mandatory=False),
    ],
)
assert scarcity.feasible is True and "core-fix" in scarcity.selected_items
```

## Related Documentation

- [README](../README.md)
- [Specification](spec.md)
- [Competitive Research](COMPETITIVE_RESEARCH.md)
- [Quickstart Example](../examples/quickstart.py)
- [License](../LICENSE)
