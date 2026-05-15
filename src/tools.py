"""Core statistics helpers (transport-agnostic)."""

from __future__ import annotations

import statistics
from typing import Any

import numpy as np
from pydantic import BaseModel, Field

from src.errors import ToolError
from src.validation import repair_and_validate


class SummarizeArgs(BaseModel):
    values: list[float] = Field(..., min_length=2)


class ZScoreArgs(BaseModel):
    value: float
    values: list[float] = Field(..., min_length=2)


class CosineArgs(BaseModel):
    vec_a: list[float] = Field(..., min_length=1)
    vec_b: list[float] = Field(..., min_length=1)


def summarize_numbers(raw: dict[str, Any]) -> dict[str, Any]:
    args = repair_and_validate(SummarizeArgs, raw)
    values = args.values
    return {
        "count": len(values),
        "mean": statistics.fmean(values),
        "median": statistics.median(values),
        "stdev": statistics.stdev(values),
        "min": min(values),
        "max": max(values),
    }


def z_score(raw: dict[str, Any]) -> dict[str, float]:
    args = repair_and_validate(ZScoreArgs, raw)
    arr = np.array(args.values, dtype=float)
    mean = float(arr.mean())
    std = float(arr.std(ddof=1))
    if std == 0:
        raise ToolError("Standard deviation is zero")
    return {"z_score": (args.value - mean) / std, "mean": mean, "stdev": std}


def cosine_similarity(raw: dict[str, Any]) -> dict[str, float]:
    args = repair_and_validate(CosineArgs, raw)
    a = np.array(args.vec_a, dtype=float)
    b = np.array(args.vec_b, dtype=float)
    if a.shape != b.shape:
        raise ToolError("Vectors must have the same length")
    denom = float(np.linalg.norm(a) * np.linalg.norm(b))
    if denom == 0:
        raise ToolError("Zero-norm vector")
    return {"cosine_similarity": float(np.dot(a, b) / denom)}
