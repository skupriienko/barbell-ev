# Competitive Research — `barbell-ev` (`v0.1.1`)

## Executive Summary

`barbell-ev` unifies four deterministic decision-hygiene checks—**Taleb 90/10 barbell allocation**, **Pascal life-hour expected-value gating**, **loss-aversion milestone escrow validation**, and **hard-scarcity 0/1 knapsack budgeting**—inside a zero-dependency Python `3.11+` package with a built-in stdio MCP server (`barbell-ev-mcp`). In the broader Python ecosystem, quantitative portfolio optimization is led by **`Riskfolio-Lib`** and **`PyPortfolioOpt`** (built on `CVXPY`), while large-scale 0/1 knapsack and budget optimization is led by **`Google OR-Tools`** (SCIP), **`PuLP`** (CBC), and **`scipy.optimize.milp`** (HiGHS). None of those scientific stacks target lightweight, zero-dependency personal/engineering bet gating or commitment-escrow verification over MCP.

## Key Research Findings

1. **`Riskfolio-Lib` Natively Supports Kelly Criterion & Tail-Risk Measures:** Built on `CVXPY` (`https://github.com/dcajasn/Riskfolio-Lib`), `Riskfolio-Lib` implements 28+ convex risk measures—including Conditional Drawdown at Risk (`CDaR`), Entropic Value at Risk (`EVaR`), and exact/approximate **logarithmic mean-risk (Kelly Criterion)** optimization (`kelly='exact'`). These align closely with Taleb-inspired tail-risk minimization on multi-asset financial portfolios.
2. **`PyPortfolioOpt` Optimizes Fast Classical Portfolio Workflows:** `robertmartin8/PyPortfolioOpt` (`https://github.com/robertmartin8/PyPortfolioOpt`) streamlines mean-variance, semi-variance, CVaR, covariance shrinkage, Black-Litterman, and discrete integer share allocation. It requires `CVXPY`, `NumPy`, `SciPy`, and `pandas`, making it heavier than a zero-dep CLI/MCP utility.
3. **`Google OR-Tools` Scales Combinatorial Budget Optimization:** `google/or-tools` (`https://github.com/google/or-tools`) wraps high-performance solvers (SCIP, GLOP, HiGHS, CP-SAT) for massive 0/1 knapsack and multi-constraint project-selection problems with thousands of variables and dependency rules.
4. **`PuLP` & `scipy.optimize.milp` Offer Ergonomic Mid-Scale MILP:** `coin-or/pulp` (`https://github.com/coin-or/pulp`) provides algebraic modeling bundled with the CBC solver, while **`scipy.optimize.milp`** (SciPy `>=1.9`, powered by **HiGHS**) gives array-based MILP without installing a separate modeling framework.
5. **Life-Hour Opportunity Cost Is Absent from Financial Optimizers:** Traditional portfolio and MILP libraries optimize purely over capital or abstract objective values. `pascal.py` explicitly incorporates `life_hours * hourly_rate` alongside monetary downside so solo engineers and small teams do not accept positive-dollar bets with negative time-adjusted asymmetry.
6. **Commitment Contracts Require Structural Verification:** Behavioral economics (loss-aversion multipliers, independent forfeit recipients, milestone weight normalization) is rarely checked programmatically. `stake.py` validates escrow specs deterministically before funds or milestones are locked.

## Competitor Profiles

### 1. `Riskfolio-Lib` (`dcajasn/Riskfolio-Lib`)
- **URL:** `https://github.com/dcajasn/Riskfolio-Lib`
- **Strengths:** Academic-grade quantitative asset allocation with 28+ convex risk measures (`CDaR`, `EVaR`, `EDaR`), hierarchical clustering (HRP/HERC/NCO), and native `kelly='exact'` logarithmic mean-risk optimization.
- **Limitations vs `barbell-ev`:** Heavy scientific dependency stack (`CVXPY`/`NumPy`/`SciPy`/`pandas`); financial-market focus with no Pascal life-hour EV, escrow verification, or MCP server.

### 2. `PyPortfolioOpt` (`robertmartin8/PyPortfolioOpt`)
- **URL:** `https://github.com/robertmartin8/PyPortfolioOpt`
- **Strengths:** Streamlined API for classical mean-variance, Black-Litterman, shrinkage, CVaR, and discrete share allocation.
- **Limitations vs `barbell-ev`:** Requires `CVXPY` stack; no native barbell convexity check, commitment-contract validator, or 0/1 scarcity knapsack CLI/MCP.

### 3. `Google OR-Tools` (`google/or-tools`)
- **URL:** `https://github.com/google/or-tools`
- **Strengths:** World-class C++/Python combinatorial optimization (SCIP, HiGHS, CP-SAT) handling thousands of budget items and complex dependency constraints.
- **Limitations vs `barbell-ev`:** Large compiled binary wheel; overkill for small team/personal scarcity budgets that need zero runtime dependencies.

### 4. `PuLP` (`coin-or/pulp`) & `scipy.optimize.milp`
- **URLs:** `https://github.com/coin-or/pulp`, `https://github.com/scipy/scipy`
- **Strengths:** `PuLP` offers clean algebraic modeling (CBC bundled, easy swap to Gurobi/CPLEX); `scipy.optimize.milp` runs modern HiGHS directly on NumPy arrays.
- **Limitations vs `barbell-ev`:** General MILP solvers without Taleb barbell, Pascal life-hour EV, loss-aversion escrow verification, or stdio MCP exposure.

## Multi-Dimensional Comparison Matrix

| Dimension | `barbell-ev` | `Riskfolio-Lib` | `PyPortfolioOpt` | `Google OR-Tools` | `PuLP` | `scipy.milp` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Zero External Runtime Deps** | Yes (`stdlib`) | No (`CVXPY`) | No (`CVXPY`) | No (C++ bind) | No (CBC) | No (NumPy/SciPy) |
| **Taleb 90/10 Barbell Check** | Yes (`barbell.py`) | Custom | Custom | No | No | No |
| **Pascal Life-Hour EV Gate** | Yes (`pascal.py`) | No | No | No | No | No |
| **Loss-Aversion Escrow Verifier** | Yes (`stake.py`) | No | No | No | No | No |
| **0/1 Knapsack Scarcity Solver** | Yes (`scarcity.py`) | No | Discrete alloc | Yes (SCIP) | Yes (CBC) | Yes (HiGHS) |
| **Kelly Criterion (Multi-Asset)** | No | Yes (`kelly='exact'`) | Limited | No | No | No |
| **Tail-Risk (`CDaR`/`EVaR`) Opt** | No | Yes (28+ measures) | CVaR only | No | No | No |
| **Massive-Scale MILP (`N > 1000`)** | No | No | No | Yes | Yes (Gurobi) | Yes (HiGHS) |
| **Built-In Stdio MCP Server** | Yes (`barbell-ev-mcp`) | No | No | No | No | No |

## When Competitors Are Strictly Superior

- **Choose `Riskfolio-Lib`** when optimizing multi-asset financial portfolios under **tail-risk constraints (`CDaR`, `EVaR`, `EDaR`)** or exact **multi-asset Kelly Criterion (`kelly='exact'`)**.
- **Choose `PyPortfolioOpt`** for fast, classical mean-variance or Black-Litterman portfolio workflows that output discrete integer share counts.
- **Choose `Google OR-Tools`** when solving **large-scale 0/1 knapsack or capital-budgeting problems** with thousands of items and inter-project dependency constraints.
- **Choose `PuLP` or `scipy.optimize.milp`** when you want algebraic MILP modeling (swappable to Gurobi/CPLEX) or built-in HiGHS solving inside an existing NumPy/SciPy stack.

## Decision Summary

| Primary Need | Recommended Tool | Why |
| :--- | :--- | :--- |
| Zero-dep barbell, life-hour EV, escrow & small knapsack via CLI/MCP | `barbell-ev` (`v0.1.1`) | Pure Python stdlib, 4 unified checks, `barbell-ev-mcp` |
| Multi-asset financial Kelly & tail-risk optimization | `Riskfolio-Lib` | 28+ convex risk measures on `CVXPY` |
| Fast classical portfolio weights & discrete shares | `PyPortfolioOpt` | Ergonomic API with shrinkage & Black-Litterman |
| Massive-scale combinatorial budget optimization | `Google OR-Tools` | Industrial SCIP/CP-SAT/HiGHS backends |
| Mid-scale algebraic or array-based MILP | `PuLP` / `scipy.optimize.milp` | Readable syntax (`PuLP`) or built-in HiGHS (`SciPy`) |

## Frequently Asked Questions

- **Does `barbell-ev` give regulated financial advice?** No. It runs deterministic allocation, EV, escrow, and knapsack checks over caller-supplied numbers.
- **Why not depend on `CVXPY` or `OR-Tools` internally?** Keeping `barbell-ev` zero-dependency ensures instant installation and execution inside restricted CI containers and stdio MCP agent loops.
- **When should I switch from `scarcity.py` to `OR-Tools`?** Whenever your project catalog scales to thousands of items or requires complex cross-item dependency constraints.

## Primary Sources

- `dcajasn/Riskfolio-Lib`: https://github.com/dcajasn/Riskfolio-Lib
- `robertmartin8/PyPortfolioOpt`: https://github.com/robertmartin8/PyPortfolioOpt
- `google/or-tools`: https://github.com/google/or-tools
- `coin-or/pulp`: https://github.com/coin-or/pulp
- `scipy/scipy` (`scipy.optimize.milp`): https://github.com/scipy/scipy

## Research Methodology

- Portfolio optimization, Kelly Criterion, and MILP solver comparisons were verified via targeted web searches.
- All `barbell-ev` modules (`barbell.py`, `pascal.py`, `stake.py`, `scarcity.py`), symbols (`ScarcityItem`, `evaluate_barbell`, `evaluate_pascal_wager`, `solve_scarcity_budget`, `verify_stake_escrow`), and CLI subcommands reflect the repository's `README.md`.
- Zero unverified benchmark figures or synthetic speedups are claimed in this document.

## Layer-by-Layer Positioning

| Layer | `barbell-ev` Role | Complementary Tool |
| :--- | :--- | :--- |
| Personal / Team Bet Hygiene | Core strength (`barbell`, `pascal`, `stake`, `scarcity`) | `barbell-ev-mcp` in agent loops |
| Market Portfolio Optimization | Out of scope | `Riskfolio-Lib` / `PyPortfolioOpt` |
| Enterprise-Scale MILP | Out of scope | `Google OR-Tools` / `PuLP` / `scipy.milp` |

## Related Documentation

- [README](../README.md)
- [Architecture](ARCHITECTURE.md)
- [Specification](spec.md)
- [Quickstart Example](../examples/quickstart.py)
- [License](../LICENSE)

## Glossary of Allocation & Optimization Terms

- **Barbell Strategy:** Bimodal allocation keeping the majority (~90%) ultra-safe and a bounded sleeve (~10%) exposed to high-convexity upside.
- **Convex Payoff:** Asymmetric outcome profile where upside grows faster than capped downside.
- **Kelly Criterion:** Logarithmic utility maximization governing optimal bet sizing for long-term geometric growth (`kelly='exact'` in `Riskfolio-Lib`).
- **CDaR / EVaR:** Conditional Drawdown at Risk and Entropic Value at Risk convex tail-risk measures.
- **0/1 Knapsack:** Combinatorial optimization selecting a subset of discrete items maximizing value without exceeding a fixed budget.
- **MILP:** Mixed-Integer Linear Programming solved by `SCIP`, `CBC`, or `HiGHS`.
- **Loss-Aversion Multiplier:** Behavioral weighting factor pricing downside penalties relative to equivalent gains.

## Adoption Checklist

1. Run `python examples/quickstart.py` to verify all four checks (`barbell`, `pascal-wager`, `verify-stake`, `solve-scarcity`) offline.
2. Enforce `mandatory=True` flags in `ScarcityItem` for non-negotiable commitments before running `solve_scarcity_budget()`.
3. Migrate multi-asset market allocations to `Riskfolio-Lib` (`CDaR`/`EVaR`, `kelly='exact'`) or `PyPortfolioOpt` once live return matrices are involved.
4. Migrate large budget catalogs (`N > 1000` items) to `Google OR-Tools` (SCIP) or `scipy.optimize.milp` (HiGHS).

## Maintenance & Re-Audit Cadence

- Review `Riskfolio-Lib`, `PyPortfolioOpt`, `Google OR-Tools`, `PuLP`, and `scipy.optimize.milp` releases annually.
- Confirm `barbell-ev` remains strictly zero-dependency on Python `3.11+` stdlib.
- Run `pytest -q` before any update to `barbell.py`, `pascal.py`, `stake.py`, or `scarcity.py`.

## Comparison Summary: Single-Bet vs. Portfolio Scale

| Scale | Recommended Tool | Notes |
| :--- | :--- | :--- |
| Solo / small-team bet hygiene (`N < 50`) | `barbell-ev` | Zero deps, instant CLI & MCP |
| Mid-scale discrete budget (`N = 50..1000`) | `PuLP` / `scipy.optimize.milp` | Algebraic or HiGHS array solver |
| Enterprise combinatorial budget (`N > 1000`) | `Google OR-Tools` | SCIP / CP-SAT / dependency constraints |
| Multi-asset financial portfolio | `Riskfolio-Lib` / `PyPortfolioOpt` | Tail risk & Kelly optimization |
