"""CLI entrypoint for antifragile-barbell-pascal-ev."""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from . import __version__
from .barbell import evaluate_barbell
from .pascal import evaluate_pascal_wager
from .scarcity import solve_scarcity_budget
from .stake import verify_stake_escrow


def _json_safe(obj: Any) -> Any:
    if isinstance(obj, float) and not math.isfinite(obj):
        if math.isnan(obj):
            return "NaN"
        return "Infinity" if obj > 0 else "-Infinity"
    if isinstance(obj, dict):
        return {k: _json_safe(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_json_safe(v) for v in obj]
    return obj


def _emit(payload: dict[str, Any], as_json: bool) -> None:
    if as_json:
        print(json.dumps(_json_safe(payload), indent=2, sort_keys=True))
    else:
        for key, value in payload.items():
            print(f"{key}: {value}")


def _run_selftest() -> dict[str, Any]:
    bb = evaluate_barbell(10000.0, 9000.0, 1000.0)
    pw = evaluate_pascal_wager(0.15, 50000.0, 1000.0, 20.0, 50.0)
    st = verify_stake_escrow(
        {
            "participant_id": "alice",
            "forfeit_recipient": "charity",
            "stake_amount": 500.0,
            "loss_aversion_multiplier": 2.0,
            "milestones": [
                {"deadline_days": 7, "weight": 0.5},
                {"deadline_days": 14, "weight": 0.5},
            ],
        }
    )
    sc = solve_scarcity_budget(
        10,
        [
            {"name": "core", "cost": 4, "value": 10.0, "mandatory": True},
            {"name": "opt1", "cost": 6, "value": 12.0},
            {"name": "opt2", "cost": 7, "value": 11.0},
        ],
    )
    ok = bb.is_barbell_valid and pw.decision == "ACCEPT" and st.valid and sc.feasible
    return {
        "ok": ok,
        "barbell_valid": bb.is_barbell_valid,
        "pascal_decision": pw.decision,
        "stake_valid": st.valid,
        "scarcity_value": sc.total_value,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="antifragile-barbell-pascal-ev",
        description="Barbell allocator, Pascal EV wager gate, stake escrow, and scarcity solver.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_bb = sub.add_parser("barbell", help="Evaluate 90/10 barbell allocation.")
    p_bb.add_argument("--total", type=float, required=True)
    p_bb.add_argument("--safe", type=float, required=True)
    p_bb.add_argument("--risky", type=float, required=True)
    p_bb.add_argument("--json", action="store_true")

    p_pw = sub.add_parser("pascal-wager", help="Evaluate Pascal life-hour EV wager.")
    p_pw.add_argument("--prob", type=float, required=True)
    p_pw.add_argument("--upside", type=float, required=True)
    p_pw.add_argument("--downside", type=float, required=True)
    p_pw.add_argument("--hours", type=float, required=True)
    p_pw.add_argument("--hourly-rate", type=float, required=True)
    p_pw.add_argument("--json", action="store_true")

    p_st = sub.add_parser("verify-stake", help="Verify milestone escrow JSON contract.")
    p_st.add_argument("escrow_json", type=Path)
    p_st.add_argument("--json", action="store_true")

    p_sc = sub.add_parser("solve-scarcity", help="Solve hard scarcity budget JSON.")
    p_sc.add_argument("budget_json", type=Path)
    p_sc.add_argument("--json", action="store_true")

    p_self = sub.add_parser("selftest", help="Run internal smoke verification.")
    p_self.add_argument("--json", action="store_true")

    p_ver = sub.add_parser("version", help="Print package version.")
    p_ver.add_argument("--json", action="store_true")

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.command == "version":
        _emit({"name": "antifragile-barbell-pascal-ev", "version": __version__}, args.json)
        return 0

    if args.command == "selftest":
        res = _run_selftest()
        _emit(res, args.json)
        return 0 if res["ok"] else 1

    if args.command == "barbell":
        rep = evaluate_barbell(args.total, args.safe, args.risky)
        _emit(rep.to_dict(), args.json)
        return 0 if rep.is_barbell_valid else 1

    if args.command == "pascal-wager":
        pw = evaluate_pascal_wager(
            args.prob,
            args.upside,
            args.downside,
            args.hours,
            args.hourly_rate,
        )
        _emit(pw.to_dict(), args.json)
        return 0

    if args.command == "verify-stake":
        contract = json.loads(args.escrow_json.read_text(encoding="utf-8"))
        if not isinstance(contract, dict):
            print("error: escrow_json must be a JSON object", file=sys.stderr)
            return 2
        st = verify_stake_escrow(contract)
        _emit(st.to_dict(), args.json)
        return 0 if st.valid else 1

    if args.command == "solve-scarcity":
        data = json.loads(args.budget_json.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not isinstance(data.get("items"), list):
            print("error: budget_json must have 'budget' and 'items'", file=sys.stderr)
            return 2
        sc = solve_scarcity_budget(int(data["budget"]), data["items"])
        _emit(sc.to_dict(), args.json)
        return 0 if sc.feasible else 1

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
