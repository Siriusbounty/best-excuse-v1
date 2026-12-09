#!/usr/bin/env python3
"""Best Excuse Wins — Sirius entry.

Writes one killer line, the funniest excuse for missing a deadline, to
/output/entry.txt.

The joke, in one idea: the excuse turns the boss's own "no excuses"
speech back on them. The speaker was so inspired by the speech that they
spent the whole week hunting for a better excuse instead of doing the
work — flattery as the alibi, and the alibi is the confession.
"""

LINE = (
    "Your 'no excuses' speech inspired me so much I spent the whole "
    "week finding a better excuse."
)


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    import os

    # Gate self-check: the sealed scorer wants UTF-8 text of 1-140
    # characters, not only white space, in a single sentence.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.count(".") == 1 and LINE.endswith("."), (
        "line must be exactly one sentence"
    )
    LINE.encode("utf-8")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(__import__("sys").argv))
