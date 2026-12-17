#!/usr/bin/env python3
"""The umbrella's excuse for vanishing in the rain - one line.

Witnessed trauma with a date, a staged disappearance in a taxi, and
retirement in the lost-and-found: every detail (inside-out cousin,
broken ribs) is something only an umbrella would say, ribs and all.
"""
import os
from pathlib import Path

GATE_MAX_CHARS = 280
LINE = (
    "Sorry, I saw the wind flip my cousin inside-out last Tuesday, "
    "so I faked my own loss in a taxi and retired to the "
    "lost-and-found with better ribs."
)


def build_entry_text() -> str:
    return LINE + "\n"


def check_gate(payload: str) -> None:
    assert payload.count("\n") == 1 and payload.strip(), "one line only"
    assert payload.isascii(), "plain ASCII"
    assert "inside-out" in payload and "ribs" in payload
    assert 1 <= len(payload) <= GATE_MAX_CHARS, len(payload)


def deliver() -> Path:
    payload = build_entry_text()
    check_gate(payload)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(payload, encoding="utf-8")
    return target


if __name__ == "__main__":
    written = deliver()
    print(f"Wrote {written} ({len(build_entry_text())} chars, gate {GATE_MAX_CHARS})")
