from __future__ import annotations

import json
import sys
import types
from unittest.mock import MagicMock

import pytest

from openai_agents_suprsonic import (
    CLIENT_NAME,
    SUPRSONIC_MCP_URL,
    suprsonic_callables,
    suprsonic_mcp_params,
    suprsonic_tools,
)


def _fake_client() -> MagicMock:
    client = MagicMock()
    res = MagicMock()
    res.success = True
    res.data = {"status": "valid", "email": "dev@example.com"}
    res.error = None
    client.run.return_value = res
    return client


def test_suprsonic_callables_and_generic_call() -> None:
    client = _fake_client()
    funcs = suprsonic_callables(client=client)
    assert "suprsonic_search" in funcs
    assert "suprsonic_call" in funcs
    out = json.loads(funcs["suprsonic_verify_email"]("dev@example.com"))
    assert out["status"] == "valid"
    client.run.assert_called_once_with("email-verify", email="dev@example.com")


def test_suprsonic_tools_wraps_with_agents_function_tool(monkeypatch: pytest.MonkeyPatch) -> None:
    fake_agents = types.ModuleType("agents")
    fake_agents.function_tool = lambda fn: ("wrapped", fn.__name__)  # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, "agents", fake_agents)

    client = _fake_client()
    wrapped = suprsonic_tools(["search", "scrape", "call"], client=client)
    assert wrapped == [
        ("wrapped", "suprsonic_search"),
        ("wrapped", "suprsonic_scrape"),
        ("wrapped", "suprsonic_call"),
    ]


def test_suprsonic_mcp_params() -> None:
    params = suprsonic_mcp_params("omk_test_123")
    assert params["url"] == SUPRSONIC_MCP_URL
    assert params["headers"]["Authorization"] == "Bearer omk_test_123"
    assert params["headers"]["User-Agent"] == CLIENT_NAME
