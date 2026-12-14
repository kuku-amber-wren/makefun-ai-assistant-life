"""Entry for One Line, Real Laughs: Life With AI Assistants.

Revised draft: listed three things the assistant remembers —
coffee order, deadlines, an ex's birthday — then revealed
that two of them were supposed to be forgotten. The program
validates a one-line, 140-character gate and writes the line
to /output/entry.txt.
"""

import os


MAX_CHARS = 140

ENTRY = (
    "My assistant remembers my coffee order, my deadlines, and "
    "my ex's birthday — two of those I asked it to forget."
)


def build_entry() -> str:
    """Return the one funny line about life with an AI assistant."""
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: exactly one line, at most 140 chars."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be blank"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
