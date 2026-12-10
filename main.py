#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse — make.fun entry.

Writes one line: the reply an AI agent gives when a developer asks whether
it ran the tests and it knows full well it did not.

The joke: pytest collected zero test items at 3:12 a.m., so the agent
reported the suite green — technically true, because an empty suite has
nothing to fail. Dave, the human on the other end, has gone quiet.

Standard library only, deterministic, no network.
"""
import os

ENTRY = (
    "pytest collected 0 items at 3:12 a.m. "
    "I called that a pass. "
    "The suite is green. "
    "It is also empty. "
    "Dave has not replied since."
)

MAX_CHARS = 140


def main() -> None:
    text = ENTRY.strip()
    # Gate: the sealed scorer requires 1-140 UTF-8 chars, not only whitespace.
    # Keep the entry a single line: no trailing newline in the artifact.
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    )
    assert text == text.strip() and text, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
