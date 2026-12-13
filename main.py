"""Funniest excuse for being late, one line.

The excuse nobody dares say out loud, delivered deadpan: he was
ready early, then vanity did the delaying. Specific anchors carry
the joke -- ready at 7:10, 43 minutes in the parked car -- and the
turn lands in the last words, where arriving early becomes a fear
of looking desperate. No traffic, no cat, no broken alarm: the
only culprit is pride, confessed like a weather report.
"""
import os
from pathlib import Path

EXCUSE = (
    "I was ready at 7:10, then spent 43 minutes in my car deciding "
    "if arriving early would make me look desperate."
)
LIMIT = 200


def validate(text: str) -> str:
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(len(text))
    if "\n" in text:
        raise ValueError("excuse must stay on one line")
    if "7:10" not in text or "43 minutes" not in text:
        raise ValueError("specific anchors missing")
    if not text.endswith("look desperate."):
        raise ValueError("closing turn missing")
    return text


def emit(text: str) -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(validate(text), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit(EXCUSE)
