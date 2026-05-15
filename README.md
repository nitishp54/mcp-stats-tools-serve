# MCP Statistics Tools Server

Production **Model Context Protocol (MCP)** service exposing deterministic math utilities for LLM agents, plus an optional **REST mirror** for health checks and direct invocation.

Companion to [ai_vs_human_text](https://github.com/nitishp54/ai_vs_human_text) (FastMCP + tool reliability patterns) with shared **`repair_and_validate`** coercion for malformed tool arguments.

## Architecture

```
Agent client (Cursor / Claude Desktop)
        |  stdio MCP
        v
   FastMCP server (src/server.py)
        |
        v
   Tool core (src/tools.py)  <---- REST /v1/tools/* (src/api.py)
        |
   Pydantic repair + NumPy/stats
```

## Tools

| MCP tool | Purpose |
|----------|---------|
| `summarize_numbers_tool` | mean, median, stdev, min, max |
| `z_score_tool` | standard score vs sample |
| `cosine_similarity_tool` | embedding vector similarity |

## Tech Stack

| Layer | Tools |
|-------|-------|
| MCP | FastMCP (`mcp` SDK) |
| REST | FastAPI, uvicorn |
| Validation | Pydantic v2, repair-and-validate |
| Numerics | NumPy, statistics |
| Packaging | Docker, docker compose |
| Tests | pytest, httpx TestClient |

## Project Structure

```
2026_2nd/
├── src/
│   ├── server.py           # MCP stdio server
│   ├── api.py              # REST health + tool routes
│   ├── tools.py            # Shared tool implementations
│   ├── validation.py       # Schema repair helpers
│   └── config.py
├── tests/
├── Dockerfile
├── docker-compose.yml
└── .env.example
```

## Getting Started

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest -q
```

### Run MCP server (stdio)

```bash
python -m src.server
```

### Run REST mirror

```bash
uvicorn src.api:app --reload --port 8080
curl http://127.0.0.1:8080/health
```

### Docker

```bash
docker compose up --build stats-api
```

## Cursor / Claude Desktop config

```json
{
  "mcpServers": {
    "stats-tools": {
      "command": "python",
      "args": ["-m", "src.server"],
      "cwd": "FULL_PATH_TO/2026_2nd"
    }
  }
}
```

## Production Patterns

| Pattern | Implementation |
|---------|----------------|
| One tool core | MCP + REST call the same functions |
| LLM-safe args | `repair_and_validate` coerces stringified numbers |
| Deterministic math | No LLM used inside tools |
| Health endpoint | `/health` lists registered tools |
| Versioned REST | `/v1/tools/*` for synthetic monitoring |

## Why MCP + REST?

Agents need **deterministic** numeric helpers. MCP exposes tools to IDE clients; REST supports load balancers, uptime checks, and integration tests without stdio harness complexity.

## License

MIT

## Author

Nitish Pawale · [GitHub](https://github.com/nitishp54) · [LinkedIn](https://www.linkedin.com/in/nitish-sanjay-pawale-/)
