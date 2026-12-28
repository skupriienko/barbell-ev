# barbell-ev Technical Specification

**Package:** `barbell-ev` (`barbell_ev`) · **Version:** `0.1.1`

## Problem Statement

Resource allocation and personal bets often cluster in fragile middle-ground options with unpriced downside and time cost.

## Architecture & Modules

- `barbell.py` — Taleb 90/10 barbell allocator (`evaluate_barbell`).
- `pascal.py` — Pascal life-hour EV wager gate (`evaluate_pascal_wager`).
- `stake.py` — Loss-aversion milestone escrow verifier (`verify_stake_escrow`).
- `scarcity.py` — Hard scarcity 0/1 knapsack budget solver (`solve_scarcity_budget`).

## Invariants & Verification

- Mandatory scarcity items are always included when feasible within `budget`.
- Escrow milestone weights must sum to `1.0` within `1e-5` tolerance.
