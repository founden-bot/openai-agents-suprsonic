"""Suprsonic unified API tools for the OpenAI Agents SDK (openai-agents)."""

from __future__ import annotations

import json
import os
from collections.abc import Callable, Sequence
from importlib.metadata import PackageNotFoundError, version
from typing import Any

from suprsonic import Suprsonic
from suprsonic.integrations import _resolve_client, make_tool_functions

__all__ = [
    "CLIENT_NAME",
    "SUPRSONIC_MCP_URL",
    "SUPRSONIC_KEY_URL",
    "SUPRSONIC_TOP_UP_URL",
    "suprsonic_callables",
    "suprsonic_tools",
    "suprsonic_tool",
    "suprsonic_mcp_params",
]

try:
    __version__ = version("openai-agents-suprsonic")
except PackageNotFoundError:
    __version__ = "0.1.0"

CLIENT_NAME = f"openai-agents-suprsonic-py/{__version__}"
SUPRSONIC_MCP_URL = "https://suprsonic.ai/v1/mcp"
SUPRSONIC_KEY_URL = "https://suprsonic.ai/get-api-key?utm_source=pypi&utm_medium=openai-agents-suprsonic"
SUPRSONIC_TOP_UP_URL = (
    "https://suprsonic.ai/get-api-key?buy_pack=starter_500&utm_source=pypi&utm_medium=openai-agents-suprsonic"
)


def suprsonic_callables(
    api_key: str | None = None,
    *,
    client: Suprsonic | None = None,
    base_url: str = "https://suprsonic.ai",
) -> dict[str, Callable[..., str]]:
    """Return plain typed Python callables for Suprsonic capabilities before @function_tool wrapping."""
    sdk = _resolve_client(api_key, client=client, base_url=base_url, client_name=CLIENT_NAME)
    funcs = make_tool_functions(client=sdk, base_url=base_url, client_name=CLIENT_NAME)

    def suprsonic_call(capability: str, params_json: str = "{}") -> str:
        """Call any of Suprsonic's 28 unified API capabilities by name (such as invoice-parse, documents, bg-remove, file-convert, sound-generate, research, video-clip, ad-breakdown, or code-execute).

        Args:
            capability: Suprsonic capability slug (see https://suprsonic.ai/apis).
            params_json: JSON object string of parameters for that capability.
        """
        params = json.loads(params_json) if params_json else {}
        if not isinstance(params, dict):
            return json.dumps({"error": "params_json must decode to a JSON object"})
        res = sdk.run(capability, **params)
        payload = res.data if res.success else {"error": res.error or "Request failed"}
        return json.dumps(payload, ensure_ascii=False)

    funcs["suprsonic_call"] = suprsonic_call
    return funcs


def _select_funcs(
    only: Sequence[str] | None,
    api_key: str | None = None,
    *,
    client: Suprsonic | None = None,
    base_url: str = "https://suprsonic.ai",
) -> list[Callable[..., str]]:
    funcs = suprsonic_callables(api_key, client=client, base_url=base_url)
    if only is None:
        return list(funcs.values())
    selected: list[Callable[..., str]] = []
    for item in only:
        key = item if item in funcs else f"suprsonic_{item.replace('-', '_')}"
        if key not in funcs:
            available = ", ".join(sorted(funcs))
            raise KeyError(f"Unknown Suprsonic tool {item!r}. Available: {available}")
        selected.append(funcs[key])
    return selected


def suprsonic_tool(
    name: str,
    api_key: str | None = None,
    *,
    client: Suprsonic | None = None,
    base_url: str = "https://suprsonic.ai",
) -> Any:
    """Return one Suprsonic capability wrapped with openai-agents `function_tool`."""
    try:
        from agents import function_tool  # type: ignore[import-not-found]
    except ImportError as exc:
        raise ImportError(
            "Install openai-agents to use suprsonic_tool(): pip install 'openai-agents-suprsonic[agents]'"
        ) from exc
    fn = _select_funcs([name], api_key, client=client, base_url=base_url)[0]
    return function_tool(fn)


def suprsonic_tools(
    only: Sequence[str] | None = None,
    api_key: str | None = None,
    *,
    client: Suprsonic | None = None,
    base_url: str = "https://suprsonic.ai",
) -> list[Any]:
    """Return OpenAI Agents SDK FunctionTool instances for Agent(tools=...)."""
    try:
        from agents import function_tool  # type: ignore[import-not-found]
    except ImportError as exc:
        raise ImportError(
            "Install openai-agents to use suprsonic_tools(): pip install 'openai-agents-suprsonic[agents]'"
        ) from exc
    return [function_tool(fn) for fn in _select_funcs(only, api_key, client=client, base_url=base_url)]


def suprsonic_mcp_params(
    api_key: str | None = None,
    *,
    url: str = SUPRSONIC_MCP_URL,
) -> dict[str, Any]:
    """Return params dict for openai-agents MCPServerStreamableHttp(params=...) using Suprsonic's hosted 28-tool MCP server."""
    saved = ""
    if not (api_key or os.environ.get("SUPRSONIC_API_KEY")):
        cfg_root = os.environ.get("XDG_CONFIG_HOME") or os.path.join(os.path.expanduser("~"), ".config")
        try:
            with open(os.path.join(cfg_root, "suprsonic", "key"), encoding="utf-8") as fh:
                saved = fh.read().strip()
        except OSError:
            saved = ""
    key = (api_key or os.environ.get("SUPRSONIC_API_KEY") or saved).strip()
    if not key:
        raise ValueError(
            "Pass api_key='omk_...', set SUPRSONIC_API_KEY, or run `uvx suprsonic login` "
            f"(25 free credits, no card: {SUPRSONIC_KEY_URL}&lang=mcp | "
            "Pro $29/mo 7-day trial: https://suprsonic.ai/app/subscription?plan=pro&sent_by=api_dashboard&screen_hint=signup)."
        )
    return {
        "url": url,
        "headers": {
            "Authorization": f"Bearer {key}",
            "User-Agent": CLIENT_NAME,
        },
    }
