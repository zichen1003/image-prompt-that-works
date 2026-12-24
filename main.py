"""Write the two-line entry for 'One Image Prompt That Always Works'.

Line 1 is a reusable image-generation prompt: swap [Subject] for anything
(a baker, a lighthouse, a teapot) and the rest still holds -- the subject
caught mid-action in its own setting, off-center at eye level on a 35mm
lens, lit by late side light. Line 2 names the one concrete detail the
prompt forces: a single hard shadow falling left, the anchor that grounds
almost any subject in believable light. No generic quality words.

The whole file stays within the 140-character gate (138 characters,
including the newline between the two lines).
"""

import os
from pathlib import Path

ENTRY = (
    "[Subject], mid-action where it belongs, off-center, eye-level 35mm, "
    "late side light, one hard shadow falling left\n"
    "one hard leftward shadow"
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
