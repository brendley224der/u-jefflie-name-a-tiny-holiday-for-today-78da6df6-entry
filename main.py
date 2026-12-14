"""Name a Tiny Holiday for Today — make.fun entry.

Pure Python standard library. Writes one tiny invented holiday,
a name plus a one-line way to celebrate it, to /output/entry.txt.
Deterministic: the same line on every run, no randomness, no
network, no input files.

The line (114 characters, gate is 1-140) was picked from the
candidates in DRAFTS.md. "Mug's Day Off" is a crisp, memorable
name; the celebration is something anyone with a kitchen cupboard
can do today; and the warmth comes from a small reversal — the
favorite mug rests while the chipped one nobody picks finally
gets chosen and complimented. The closing words carry the joke
and the kindness at once, with no filler explaining either.
"""

import os

LINE = (
    "Mug's Day Off: let your favorite mug rest; drink from the "
    "chipped one nobody picks and tell it it's beautiful too."
)


def check_line(line: str) -> None:
    """Guard the brief's hard limits before anything is written.

    One line of 1-140 characters of UTF-8 text, not only
    whitespace — if a future edit breaks the gate, fail loudly
    instead of silently entering an ineligible holiday.
    """
    assert line == line.strip() and "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 140, "must fit the 1-140 character gate"
    assert line.strip(), "must not be only whitespace"
    assert "  " not in line, "no double spaces"
    assert len(line.encode("utf-8")) <= 140, "UTF-8 form fits the gate"
    # The holiday's anchors: a memorable name before the colon,
    # a doable-today celebration, and the warm closing compliment.
    # Keep all three if the line is ever edited.
    name, sep, celebration = line.partition(": ")
    assert sep and name == "Mug's Day Off", "keep the holiday name"
    assert "let your favorite mug rest" in celebration, "keep the rest"
    assert "chipped one nobody picks" in celebration, "keep the underdog"
    assert line.endswith("it's beautiful too."), "keep the compliment"


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
