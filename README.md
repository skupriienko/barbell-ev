# antifragile-barbell-pascal-ev

[![CI](https://github.com/skupriienko/antifragile-barbell-pascal-ev/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/antifragile-barbell-pascal-ev/actions/workflows/ci.yml)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![Zero Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)
![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-purple.svg)
![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-green.svg)
[![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-teal.svg)](https://skupriienko.github.io/#ai-lab)

> Zero-dependency Taleb 90/10 barbell allocator & hormetic stress tester, Pascal life-hour EV wager gate, loss-aversion milestone escrow verifier, and scarcity constraint solver.

## Why It Exists

High-stakes engineering and capital decisions routinely fail from fragile middle-ground allocations, ignored time opportunity costs, and unverified commitment stakes. `antifragile-barbell-pascal-ev` codifies four asymmetric decision filters into a deterministic, zero-dependency CLI and MCP server.

## First-Principles Architecture

- **`barbell.py`**: `evaluate_barbell` — Taleb 90/10 barbell capital/time allocator and hormetic convexity stress tester.
- **`pascal.py`**: `evaluate_pascal_wager` — Life-hour opportunity-cost and Pascal asymmetric expected-value wager gate.
- **`stake.py`**: `verify_stake_escrow` — Loss-aversion milestone escrow contract verifier.
- **`scarcity.py`**: `solve_scarcity_budget` — Hard resource/budget scarcity constraint solver via greedy efficiency knapsack.
- **`cli.py` & `mcp_server.py`**: 6 CLI subcommands (`barbell`, `pascal-wager`, `verify-stake`, `solve-scarcity`, `selftest`, `version`) and 4 MCP tools.

## Installation

```bash
pip install "git+https://github.com/skupriienko/antifragile-barbell-pascal-ev.git"
```

## CLI Quickstart

```bash
antifragile-barbell-pascal-ev barbell --total 10000 --safe 9000 --risky 1000 --json
antifragile-barbell-pascal-ev pascal-wager --prob 0.15 --upside 50000 --downside 1000 --hours 20 --hourly-rate 50 --json
antifragile-barbell-pascal-ev selftest
```

## Python API Quickstart

```python
from antifragile_barbell_pascal_ev import evaluate_barbell, evaluate_pascal_wager

barbell_report = evaluate_barbell(total=10000.0, safe=9000.0, risky=1000.0)
wager_report = evaluate_pascal_wager(prob=0.15, upside=50000.0, downside=1000.0, hours=20.0, hourly_rate=50.0)
```

## MCP Server Configuration

Add `antifragile-barbell-pascal-ev-mcp` (`protocolVersion: 2026-07-28`) to any stdio-compatible MCP client:

```json
{
  "mcpServers": {
    "antifragile-barbell-pascal-ev": {
      "command": "antifragile-barbell-pascal-ev-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under **Apache-2.0** for open-source and **Community Seed** use (free for organizations with `<200` employees and `<$10M` annual revenue). See [`LICENSE`](LICENSE) and [`LICENSE-COMMERCIAL.md`](LICENSE-COMMERCIAL.md) for commercial SLA and enterprise licensing terms.
