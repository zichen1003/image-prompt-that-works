#!/usr/bin/env python3
"""A reusable image prompt, plus the one detail it forces.

Revision: "mid-action" only fits subjects that move, so the prompt
now asks for the subject doing what it does, where it belongs --
true of a baker, a lighthouse, a teapot or a racehorse alike.
Everything after [Subject] stays subject-independent: a fixed
believable camera, one directional light source, and a single
shadow nearly any physical subject would cast. No generic quality
words; the specificity comes from the camera, the light and the
shadow, not from adjectives like "stunning" or "8k".

Format, per the bounty: exactly two lines. Line 1 is the prompt,
line 2 names the one concrete visual detail it forces. The gate
allows 140 characters in total, newline included.
"""

import os
from pathlib import Path

CLAUSES = [
    "[Subject], doing its thing where it belongs",
    "off-center",
    "eye-level 35mm",
    # Low, not just sideways: it is what makes the forced shadow
    # long and readable instead of a faint pool under the subject.
    "low side light",
    "one shadow falling left",
]

# Line 2 restates the forced detail on its own, as the format asks.
DETAIL = "one shadow falling left"

ENTRY = ", ".join(CLAUSES) + "\n" + DETAIL

MAX_CHARS = 140
# Generic quality words the judge brief tells entrants to avoid.
BANNED = ("stunning", "beautiful", "realistic", "8k")


def validate(entry: str) -> str:
    """Fail loudly rather than write an entry the gate would reject."""
    lines = entry.split("\n")
    if len(lines) != 2 or not all(line.strip() for line in lines):
        raise ValueError("entry must be exactly two non-empty lines")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate is {MAX_CHARS}")
    lowered = entry.lower()
    for word in BANNED:
        if word in lowered:
            raise ValueError(f"entry uses banned quality word: {word}")
    if lines[1] not in lines[0]:
        raise ValueError("line 2 must name a detail line 1 actually forces")
    return entry


def write_entry(entry: str) -> Path:
    """Write to /output/entry.txt, with a local fallback.

    ENTRY_OUTPUT (or OUTPUT_PATH) overrides the destination for
    local testing. If the default /output location is not writable
    (running outside the harness), fall back to ./output/entry.txt
    instead of crashing.
    """
    override = os.environ.get("ENTRY_OUTPUT") or os.environ.get("OUTPUT_PATH")
    candidates = [Path(override)] if override else [
        Path("/output/entry.txt"),
        Path("output/entry.txt"),
    ]
    last_error: OSError | None = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(entry, encoding="utf-8")
            return target
        except OSError as exc:  # try the next candidate, if any
            last_error = exc
    raise last_error  # type: ignore[misc]


def main() -> None:
    entry = validate(ENTRY)
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()
