"""Pydantic validation with deterministic repair for tool arguments."""

from __future__ import annotations

from typing import TypeVar

from pydantic import BaseModel, ValidationError

T = TypeVar("T", bound=BaseModel)


def repair_and_validate(model: type[T], payload: dict) -> T:
    try:
        return model.model_validate(payload)
    except ValidationError:
        coerced = {key: _coerce(value) for key, value in payload.items()}
        return model.model_validate(coerced)


def _coerce(value):
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        lowered = value.strip().lower()
        if lowered in {"true", "false"}:
            return lowered == "true"
        try:
            if "." in value:
                return float(value)
            return int(value)
        except ValueError:
            return value
    if isinstance(value, list):
        return [_coerce(v) for v in value]
    return value
