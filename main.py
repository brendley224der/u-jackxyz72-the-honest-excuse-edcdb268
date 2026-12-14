"""The Honest Excuse — make.fun entry.

Pure Python standard library. Writes one line — the excuse given to a
boss for missing a deadline — to /output/entry.txt. Deterministic: the
same line on every run, no randomness, no network, no input files.

The line was picked from the candidates in DRAFTS.md against the judge's
order of weights: first an excuse a boss might actually accept (it opens
with an apology, owns the fault, and says the work is done), then funny
(the confession that 'nearly done' meant mostly worrying, turned by panic
taking over as project manager), then honest and specific (three days of
standups, twenty minutes of actual work), then recognisable from any
working week. It is slightly too honest to be safe — it admits the
standup updates were theatre — but it lands as self-aware rather than as
a complaint, because it blames nobody but the speaker.
"""

import os

LINE = (
    "Sorry it's late, but it's done — for three days I told standup "
    "'nearly done' while mostly just worrying about it; the work itself "
    "took twenty minutes once panic took over as project manager."
)


def check_line(line: str) -> None:
    """Guard the brief's hard limits before anything is written.

    One line of 1-280 characters of UTF-8 text, not only whitespace — if
    a future edit breaks the gate, fail loudly instead of silently
    entering an ineligible line.
    """
    assert line == line.strip() and "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 280, "must fit the 1-280 character gate"
    assert line.strip(), "must not be only whitespace"
    assert "  " not in line, "no double spaces"
    line.encode("utf-8")  # must be valid UTF-8 text for the gate
    # The brief's winning shape: apologise and own it, confess the
    # standup theatre, and land the closing turn. Keep all three anchors
    # if the line is ever edited.
    assert line.startswith("Sorry it's late, but it's done"), "own it first"
    assert "'nearly done'" in line, "keep the confession"
    assert line.endswith("project manager."), "keep the closing turn"


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
