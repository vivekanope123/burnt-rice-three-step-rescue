"""Save the burnt rice in exactly three steps.

Gate: /output/entry.txt, UTF-8, 1-280 characters.
Judge order: three-step rescue of the edible top layer, practical
with tools at hand, fluffy texture kept, burnt smell and charred
bits kept out, short clear writing.
"""

import os
from pathlib import Path

STEPS = [
    "1. Off the heat, lid on, rest 5 minutes; never stir or scrape.",
    "2. Spoon only the pale top rice into a clean bowl, stopping "
    "2cm above the scorched layer.",
    "3. Lay a slice of white bread on top, lid on 5 minutes to pull "
    "the smoke, then discard it and fluff gently.",
]

TEXT = " ".join(STEPS)


def verify(text):
    assert 1 <= len(text) <= 280, len(text)
    assert len(STEPS) == 3
    for marker in ("1.", "2.", "3."):
        assert marker in text
    assert "4." not in text
    assert "white bread" in text and "2cm above" in text


def main():
    verify(TEXT)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
