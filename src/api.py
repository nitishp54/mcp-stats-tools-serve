"""Optional REST mirror for health checks and direct tool invocation."""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.errors import ToolError
from src.tools import cosine_similarity, summarize_numbers, z_score

app = FastAPI(title="Stats Tools API", version="1.0.0")


class SummarizeRequest(BaseModel):
    values: list[float] = Field(..., min_length=2)


class ZScoreRequest(BaseModel):
    value: float
    values: list[float] = Field(..., min_length=2)


class CosineRequest(BaseModel):
    vec_a: list[float]
    vec_b: list[float]


@app.get("/health")
def health():
    return {
        "status": "ok",
        "tools": ["summarize_numbers", "z_score", "cosine_similarity"],
        "transports": ["mcp-stdio", "rest"],
    }


@app.post("/v1/tools/summarize")
def summarize(body: SummarizeRequest):
    return summarize_numbers(body.model_dump())


@app.post("/v1/tools/z-score")
def zscore(body: ZScoreRequest):
    try:
        return z_score(body.model_dump())
    except ToolError as exc:
        raise HTTPException(status_code=400, detail=exc.message) from exc


@app.post("/v1/tools/cosine-similarity")
def cosine(body: CosineRequest):
    try:
        return cosine_similarity(body.model_dump())
    except ToolError as exc:
        raise HTTPException(status_code=400, detail=exc.message) from exc
