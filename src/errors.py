"""Domain errors."""

from __future__ import annotations


class ToolError(Exception):
    code = "tool_error"

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message
