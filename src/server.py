"""FastMCP stdio server exposing statistics tools."""

from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from src.config import get_settings
from src.tools import cosine_similarity, summarize_numbers, z_score

settings = get_settings()
mcp = FastMCP(settings.mcp_server_name)


@mcp.tool()
def summarize_numbers_tool(values: list[float]) -> dict[str, Any]:
    """Return mean, median, stdev, min, and max for a numeric list."""
    return summarize_numbers({"values": values})


@mcp.tool()
def z_score_tool(value: float, values: list[float]) -> dict[str, float]:
    """Compute z-score of value relative to sample values."""
    return z_score({"value": value, "values": values})


@mcp.tool()
def cosine_similarity_tool(vec_a: list[float], vec_b: list[float]) -> dict[str, float]:
    """Cosine similarity between two equal-length vectors."""
    return cosine_similarity({"vec_a": vec_a, "vec_b": vec_b})


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
