"""Pause gate. A paused desk emits no signal."""

from __future__ import annotations


def emit_signal(paused: bool, proposal: str) -> str | None:
    if paused:
        return None
    return proposal
