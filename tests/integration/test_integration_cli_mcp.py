"""Integration tests for CLI and MCP 2026-07-28 stdio server."""

from __future__ import annotations

import io
import json
from pathlib import Path

from antifragile_barbell_pascal_ev.cli import main as cli_main
from antifragile_barbell_pascal_ev.mcp_server import (
    MCP_PROTOCOL_VERSION,
    TOOLS,
    serve_stdio,
)


def test_integration_cli_commands(tmp_path: Path) -> None:
    assert cli_main(["version", "--json"]) == 0
    assert cli_main(["selftest", "--json"]) == 0
    assert (
        cli_main(["barbell", "--total", "1000", "--safe", "900", "--risky", "100", "--json"]) == 0
    )
    assert (
        cli_main(
            [
                "pascal-wager",
                "--prob",
                "0.2",
                "--upside",
                "10000",
                "--downside",
                "100",
                "--hours",
                "5",
                "--hourly-rate",
                "50",
                "--json",
            ]
        )
        == 0
    )

    escrow_file = tmp_path / "escrow.json"
    escrow_file.write_text(
        json.dumps(
            {
                "participant_id": "alice",
                "forfeit_recipient": "charity",
                "stake_amount": 100,
                "milestones": [{"deadline_days": 7, "weight": 1.0}],
            }
        ),
        encoding="utf-8",
    )
    assert cli_main(["verify-stake", str(escrow_file), "--json"]) == 0

    budget_file = tmp_path / "budget.json"
    budget_file.write_text(
        json.dumps({"budget": 10, "items": [{"name": "x", "cost": 4, "value": 9}]}),
        encoding="utf-8",
    )
    assert cli_main(["solve-scarcity", str(budget_file), "--json"]) == 0


def test_integration_mcp_stdio_roundtrip() -> None:
    assert len(TOOLS) >= 4
    reqs = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "barbell_allocate_and_stress",
                "arguments": {"total": 10000, "safe": 9000, "risky": 1000},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "scarcity_solve_budget",
                "arguments": {
                    "budget": 5,
                    "items": [{"name": "a", "cost": 3, "value": 7}],
                },
            },
        },
    ]
    in_buf = io.StringIO("\n".join(json.dumps(r) for r in reqs) + "\n")
    out_buf = io.StringIO()
    assert serve_stdio(stdin=in_buf, stdout=out_buf) == 0

    lines = [json.loads(line) for line in out_buf.getvalue().splitlines() if line.strip()]
    assert len(lines) == 4
    assert lines[0]["result"]["protocolVersion"] == MCP_PROTOCOL_VERSION
    assert len(lines[1]["result"]["tools"]) == 4
    bb_out = json.loads(lines[2]["result"]["content"][0]["text"])
    assert bb_out["is_barbell_valid"] is True
    sc_out = json.loads(lines[3]["result"]["content"][0]["text"])
    assert sc_out["selected_items"] == ["a"]
