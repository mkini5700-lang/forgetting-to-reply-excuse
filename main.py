#!/usr/bin/env python3
"""Entry program: emit one standalone excuse sentence.

The sentence is validated (length, single-sentence shape, plain
one-line text) before anything touches disk, then written to
/output/entry.txt with mode 0644 so the scorer can read it.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200

ENTRY_TEXT = (
    "Sorry, I answered you out loud at a red light and spent all day "
    "annoyed at my steering wheel for never passing it on."
)


def validate(text: str) -> str:
    """Return the text unchanged, or raise if it breaks the gate rules."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # One sentence: exactly one terminal full stop, at the very end,
    # and no other sentence-ending punctuation inside.
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in '.'")
    if "!" in text or "?" in text:
        raise ValueError("entry must not contain '!' or '?'")
    return text


def write_entry(text: str, destination: Path = OUTPUT_PATH) -> Path:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")
    destination.chmod(0o644)
    return destination


def main() -> None:
    write_entry(validate(ENTRY_TEXT))


if __name__ == "__main__":
    main()
