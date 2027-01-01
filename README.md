# openai-agents-suprsonic

Give **OpenAI Agents SDK (`openai-agents`)** agents 28 live web, verification, voice, and media tools through **one API key** (`SUPRSONIC_API_KEY`).

Replace 8 separate provider keys (SerpApi/Tavily, Firecrawl, ZeroBounce, People Data Labs, BuiltWith, ElevenLabs, Deepgram, ScreenshotOne) with one unified API and automatic failover ($0 on failed calls).

## Install

```bash
pip install openai-agents-suprsonic openai-agents
```

Get an API key with **25 free credits** (no card required): [suprsonic.ai/get-api-key](https://suprsonic.ai/get-api-key?utm_source=pypi&utm_medium=openai-agents-suprsonic)

```bash
export SUPRSONIC_API_KEY=omk_your_key
```

## Quickstart with OpenAI Agents SDK (`@function_tool`)

```python
import asyncio
from agents import Agent, Runner
from openai_agents_suprsonic import suprsonic_tools

agent = Agent(
    name="Research & Enrichment Agent",
    instructions="Search the live web, scrape pages to Markdown, enrich company domains, and verify work emails.",
    tools=suprsonic_tools(["search", "scrape", "enrich_company", "verify_email"]),
)

async def main():
    result = await Runner.run(agent, "Enrich stripe.com and summarize their latest pricing page.")
    print(result.final_output)

asyncio.run(main())
```

## Hosted MCP Server Option (All 28 Tools Over Streamable HTTP)

Connect directly to Suprsonic's hosted MCP server (`https://suprsonic.ai/v1/mcp`) with `MCPServerStreamableHttp`:

```python
from agents import Agent
from agents.mcp import MCPServerStreamableHttp
from openai_agents_suprsonic import suprsonic_mcp_params

async with MCPServerStreamableHttp(params=suprsonic_mcp_params(), name="suprsonic") as server:
    agent = Agent(name="Unified Agent", mcp_servers=[server])
```

## Pricing (Prepaid Packs, Plans, or Keyless Pay-Per-Call)

- **Free start:** 25 free credits on email confirmation (no card required).
- **One-time credit packs (valid for 12 months):** [$9 Starter Pack (500 credits)](https://suprsonic.ai/get-api-key?buy_pack=starter_500&utm_source=pypi&utm_medium=openai-agents-suprsonic), $25 Builder Pack (2,000 credits), $29 Developer Pack (2,500 credits), up to $250 Growth Pack (23,000 credits).
- **Recurring API plans:** Pro at $29/mo with optional auto-top-up ([suprsonic.ai/plans](https://suprsonic.ai/plans)).
- **Keyless pay-per-call (x402 / Stripe MPP):** 28 endpoints at `$0.01-$0.18/call` ([suprsonic.ai/pay-per-call](https://suprsonic.ai/pay-per-call)).

## Also Available For

- **TypeScript OpenAI Agents SDK:** `npm install openai-agents-suprsonic`
- **Hosted MCP Server (Claude, Codex, Cursor, VS Code):** [suprsonic.ai/mcp](https://suprsonic.ai/mcp)
- **n8n Verified Community Node:** `npm install n8n-nodes-suprsonic` ([suprsonic.ai/integrations/n8n](https://suprsonic.ai/integrations/n8n))
- **Official Make.com App:** [suprsonic.ai/integrations/make](https://suprsonic.ai/integrations/make)

## Try Live (Zero Login), Starter Templates & Pricing

- **Zero-login browser playground:** [suprsonic.ai/playground](https://suprsonic.ai/playground?utm_source=pypi&utm_medium=openai-agents-suprsonic)
- **Ready-to-run starter template:** [https://github.com/founden-bot/suprsonic-mcp-cookbook/tree/main/starters/openai-agents-sdk](https://github.com/founden-bot/suprsonic-mcp-cookbook/tree/main/starters/openai-agents-sdk)
- **Hosted Streamable HTTP MCP (all 29 tools):** `https://suprsonic.ai/v1/mcp` or focused servers `/v1/mcp/web`, `/v1/mcp/enrich`, `/v1/mcp/voice`, `/v1/mcp/video`, plus keyless x402 `/api/pay/mcp`
- **Pricing ($0 on failed calls):** 25 free credits (no card) at [suprsonic.ai/get-api-key](https://suprsonic.ai/get-api-key?utm_source=pypi&utm_medium=openai-agents-suprsonic), prepaid packs (valid for 12 months) from [$9 Starter Pack (500 credits)](https://suprsonic.ai/get-api-key?buy_pack=starter_500&utm_source=pypi&utm_medium=openai-agents-suprsonic), Pro $29/mo (7-day / 300-credit free trial) at [suprsonic.ai/plans](https://suprsonic.ai/plans), or [$290 Pro Annual Pass (24,000 credits)](https://suprsonic.ai/get-api-key?buy_pack=annual_pro_290&utm_source=pypi&utm_medium=openai-agents-suprsonic).


## Zero-Copy CLI Login & Multi-Arch Docker MCP Containers

- **Zero-copy terminal login (saves `~/.config/suprsonic/key`):** `uvx suprsonic login` (automatically read by `suprsonic_mcp_params()` and `suprsonic_tools()`).
- **Official MCP Registry OCI Containers (`linux/amd64` + `linux/arm64`, 1-click browser login inside Claude/Cursor/Codex):**
  - Full server: `docker run -i --rm suprsonicai/mcp-server`
  - Focused servers: `suprsonicai/web-mcp-server`, `suprsonicai/video-mcp-server`, `suprsonicai/voice-mcp-server`, `suprsonicai/enrichment-mcp-server`
- **1-Click Stripe Funding (failed calls always cost $0):**
  - [$9 Starter Pack (500 credits, valid for 12 months)](https://suprsonic.ai/get-api-key?buy_pack=starter_500&utm_source=github&utm_medium=openai-agents-suprsonic)
  - [$29 Developer Pack (2,500 credits valid for 12 months)](https://suprsonic.ai/get-api-key?buy_pack=dev_29&utm_source=github&utm_medium=openai-agents-suprsonic)
  - [Start Pro 7-day free trial ($29/mo, 2,000 cr/mo)](https://suprsonic.ai/app/subscription?plan=pro&sent_by=api_dashboard&screen_hint=signup)
  - [$290 Pro Annual Pass (24,000 credits valid for 12 months, save $58)](https://suprsonic.ai/get-api-key?buy_pack=annual_pro_290&utm_source=github&utm_medium=openai-agents-suprsonic)

## Q1 2027 Live Production Benchmark (Search, Scrape, Enrichment, Speech, Image)

Measured across 100,000+ live production calls (`2026-12-02` to `2027-01-01 UTC`, verifiable live via `curl -s https://suprsonic.ai/api/v1/reliability`; `5,257` failed calls in the last 7 days billed **`$0` / 0 credits**):

| Capability | Endpoint | 30-Day Success | p50 Latency | Credits / Call | Volume Balance Rate |
|---|---|---:|---:|---:|---|
| Google SERP Search | `POST /v1/search` (`serp`) | 99.9% | 1,236 ms | 1 | $3 / 1,000 calls |
| Web Scrape (Markdown) | `POST /v1/scrape` (`fast` / `standard`) | 86.5% / 85.2% | 1,975 ms / 2,047 ms | 1 / 2 | $1 / 1k or $5 / 1k |
| Company Enrichment | `POST /v1/companies/find` | 98.8% | 6,354 ms | 2 | $10 / 1,000 calls |
| Speech (TTS / STT) | `POST /v1/speech/synthesize` / `transcribe` | 97.4% / 96.9% | 3,179 ms / 606 ms | 2 | Credit packs / plans |
| AI Image Generation | `POST /v1/images/generate` | 100.0% | 8,004 ms | 1 to 5 | Credit packs / plans |

- **Copy-paste 5-API starter pipeline (Python & TypeScript):** [suprsonic-mcp-cookbook/starters/q1-2027-five-api-pipeline](https://github.com/founden-bot/suprsonic-mcp-cookbook/tree/main/starters/q1-2027-five-api-pipeline)
- **Zero-login live playground:** [suprsonic.ai/playground](https://suprsonic.ai/playground)
- **1-Click OAuth MCP Install:** [Install in Cursor](https://suprsonic.ai/mcp?client=cursor) | [Install in VS Code](https://suprsonic.ai/mcp?client=vscode) | [Claude Code & Codex](https://suprsonic.ai/mcp)
- **Funding & Auto-Top-Up:** 25 free credits on [suprsonic.ai/get-api-key](https://suprsonic.ai/get-api-key), prepaid Stripe packs from $9 (valid 12 months, optional Auto-Top-Up at 50 credits) on [suprsonic.ai/plans](https://suprsonic.ai/plans), or [Start 7-day Pro Trial ($0 today, 300 credits)](https://suprsonic.ai/app/subscription?plan=pro&sent_by=playground&screen_hint=signup). CLI refill: `npx suprsonic credits` / `suprsonic credits`.
