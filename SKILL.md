---
name: barbell-ev
description: Zero-dependency Taleb 90/10 barbell allocator & hormetic stress tester, Pascal life-hour EV wager gate, loss-aversion milestone escrow verifier, and scarcity constraint solver with CLI and MCP 2026-07-28 stdio server.
---

# `barbell-ev`

Deterministic asymmetric decision & scarcity toolkit (`dependencies=[]`, Python 3.11+).

## CLI Usage

```bash
barbell-ev barbell --total 10000 --safe 9000 --risky 1000 --json
barbell-ev pascal-wager --prob 0.15 --upside 50000 --downside 1000 --hours 20 --hourly-rate 50 --json
barbell-ev verify-stake path/to/escrow.json --json
barbell-ev solve-scarcity path/to/budget.json --json
barbell-ev selftest --json
barbell-ev version --json
```

## MCP Server (`2026-07-28` stdio JSON-RPC 2.0)

Start via `barbell-ev-mcp` (4 MiB frame guard):
- `barbell_allocate_and_stress`: Evaluate 90/10 barbell allocation and hormetic shock convexity.
- `pascal_evaluate_wager`: Compute life-hour opportunity cost and Pascal expected-value gate.
- `stake_verify_escrow`: Verify loss-aversion milestone escrow contract invariants.
- `scarcity_solve_budget`: Solve hard budget/resource scarcity constraints.
