"""Deterministic make.fun entry for ETH Tomorrow: Sharpest Price Call Wins."""

from pathlib import Path
import re
import sys

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 240

ENTRY_TEXT = (
    "ETH rallies toward $1,500 on 10 Dec 2026 as today's 9 Dec US Fed rate "
    "decision ends the quantum-scare flush from the $1,243 low. "
    "This long call is invalidated by an ETH/USD UTC daily close below "
    "$1,395, proving $1,400 support failed."
)


def validate_entry(text: str) -> None:
    """Validate competition gate constraints before writing."""
    if not text or not text.strip():
        raise ValueError("Entry text must not be empty or whitespace only.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry text exceeds {MAX_CHARS} chars ({len(text)}).")
    if "~" in text:
        raise ValueError("Entry text must not contain approximation markers.")
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    if not (1 <= len(sentences) <= 2):
        raise ValueError(f"Expected 1 or 2 sentences, got {len(sentences)}.")


def main() -> int:
    text = ENTRY_TEXT.strip()
    validate_entry(text)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
