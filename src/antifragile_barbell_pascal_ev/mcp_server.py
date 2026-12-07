"""MCP 2026-07-28 stdio JSON-RPC 2.0 server for antifragile-barbell-pascal-ev."""

from __future__ import annotations

import json
import math
import sys
from typing import Any, TextIO

from . import __version__
from .barbell import evaluate_barbell
from .pascal import evaluate_pascal_wager
from .scarcity import solve_scarcity_budget
from .stake import verify_stake_escrow

MCP_PROTOCOL_VERSION = "2026-07-28"
SERVER_NAME = "antifragile-barbell-pascal-ev-mcp"
SERVER_VERSION = __version__
MAX_PAYLOAD_BYTES = 4 * 1024 * 1024  # 4 MiB payload guard

TOOLS: list[dict[str, Any]] = [
    {
        "name": "barbell_allocate_and_stress",
        "description": "Evaluate 90/10 barbell allocation and hormetic shock convexity.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "total": {"type": "number"},
                "safe": {"type": "number"},
                "risky": {"type": "number"},
            },
            "required": ["total", "safe", "risky"],
        },
    },
    {
        "name": "pascal_evaluate_wager",
        "description": "Compute life-hour opportunity cost and Pascal expected-value wager gate.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "prob_upside": {"type": "number"},
                "upside_value": {"type": "number"},
                "downside_cost": {"type": "number"},
                "life_hours": {"type": "number"},
                "hourly_rate": {"type": "number"},
            },
            "required": [
                "prob_upside",
                "upside_value",
                "downside_cost",
                "life_hours",
                "hourly_rate",
            ],
        },
    },
    {
        "name": "stake_verify_escrow",
        "description": "Verify loss-aversion milestone escrow contract invariants.",
        "inputSchema": {
            "type": "object",
            "properties": {"contract": {"type": "object"}},
            "required": ["contract"],
        },
    },
    {
        "name": "scarcity_solve_budget",
        "description": "Solve hard budget/resource scarcity constraints to maximize total value.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "budget": {"type": "integer", "minimum": 0},
                "items": {"type": "array", "items": {"type": "object"}},
            },
            "required": ["budget", "items"],
        },
    },
]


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


def _jsonrpc_result(req_id: Any, result: Any) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def _jsonrpc_error(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _tool_text_response(data: dict[str, Any], is_error: bool = False) -> dict[str, Any]:
    return {
        "content": [{"type": "text", "text": json.dumps(_json_safe(data), sort_keys=True)}],
        "isError": is_error,
    }


def _dispatch_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == "barbell_allocate_and_stress":
        try:
            rep = evaluate_barbell(
                float(arguments["total"]),
                float(arguments["safe"]),
                float(arguments["risky"]),
            )
            return _tool_text_response(rep.to_dict(), is_error=not rep.is_barbell_valid)
        except (KeyError, TypeError, ValueError) as exc:
            return _tool_text_response({"error": str(exc)}, is_error=True)

    if name == "pascal_evaluate_wager":
        try:
            pw = evaluate_pascal_wager(
                float(arguments["prob_upside"]),
                float(arguments["upside_value"]),
                float(arguments["downside_cost"]),
                float(arguments["life_hours"]),
                float(arguments["hourly_rate"]),
            )
            return _tool_text_response(pw.to_dict())
        except (KeyError, TypeError, ValueError) as exc:
            return _tool_text_response({"error": str(exc)}, is_error=True)

    if name == "stake_verify_escrow":
        contract = arguments.get("contract")
        if not isinstance(contract, dict):
            return _tool_text_response({"error": "'contract' object required"}, is_error=True)
        st = verify_stake_escrow(contract)
        return _tool_text_response(st.to_dict(), is_error=not st.valid)

    if name == "scarcity_solve_budget":
        budget = arguments.get("budget")
        items = arguments.get("items")
        if isinstance(budget, bool) or not isinstance(budget, int) or not isinstance(items, list):
            return _tool_text_response(
                {"error": "'budget' int and 'items' array required"},
                is_error=True,
            )
        try:
            sc = solve_scarcity_budget(budget, items)
            return _tool_text_response(sc.to_dict(), is_error=not sc.feasible)
        except ValueError as exc:
            return _tool_text_response({"error": str(exc)}, is_error=True)

    raise KeyError(name)


def handle_raw_line(raw_line: str) -> dict[str, Any] | None:
    """Process a single JSON-RPC 2.0 request line with a 4 MiB payload guard."""
    encoded_len = len(raw_line.encode("utf-8"))
    if encoded_len > MAX_PAYLOAD_BYTES:
        return _jsonrpc_error(
            None,
            -32600,
            f"Payload exceeds 4 MiB limit ({encoded_len} bytes > {MAX_PAYLOAD_BYTES})",
        )
    try:
        req = json.loads(raw_line)
    except json.JSONDecodeError as exc:
        return _jsonrpc_error(None, -32700, f"Parse error: {exc}")

    if not isinstance(req, dict) or req.get("jsonrpc") != "2.0":
        return _jsonrpc_error(None, -32600, "Invalid JSON-RPC 2.0 request")

    req_id = req.get("id")
    method = req.get("method")
    params = req.get("params") or {}
    if not isinstance(method, str):
        return _jsonrpc_error(req_id, -32600, "Missing method name")

    if req_id is None and method.startswith("notifications/"):
        return None

    if method == "initialize":
        return _jsonrpc_result(
            req_id,
            {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        )

    if method == "ping":
        return _jsonrpc_result(req_id, {})

    if method == "tools/list":
        return _jsonrpc_result(req_id, {"tools": TOOLS})

    if method == "tools/call":
        if not isinstance(params, dict):
            return _jsonrpc_error(req_id, -32602, "params must be an object")
        tool_name = params.get("name")
        arguments = params.get("arguments") or {}
        if not isinstance(tool_name, str) or not isinstance(arguments, dict):
            return _jsonrpc_error(req_id, -32602, "Invalid tool name or arguments")
        try:
            res = _dispatch_tool(tool_name, arguments)
            return _jsonrpc_result(req_id, res)
        except KeyError:
            return _jsonrpc_error(req_id, -32602, f"Unknown tool: {tool_name}")

    return _jsonrpc_error(req_id, -32601, f"Method not found: {method}")


def serve_stdio(stdin: TextIO | None = None, stdout: TextIO | None = None) -> int:
    """Run blocking stdio JSON-RPC 2.0 loop."""
    in_stream = stdin or sys.stdin
    out_stream = stdout or sys.stdout
    for line in in_stream:
        stripped = line.strip()
        if not stripped:
            continue
        response = handle_raw_line(stripped)
        if response is not None:
            out_stream.write(json.dumps(response, separators=(",", ":")) + "\n")
            out_stream.flush()
    return 0


def main() -> int:
    """MCP server entrypoint."""
    return serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
