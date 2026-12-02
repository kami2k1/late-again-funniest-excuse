#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

One line, the funniest excuse for turning up late to work, written to
/output/entry.txt for the judge.

The joke: a swan — famously territorial, famously unbothered by humans —
has taken the car hostage on the driveway, and the only sensible response
is diplomacy, not escalation. Straight face, no setup, no follow-up needed.
"""

import os

LINE = "Sorry I'm late, a swan held my car hostage on the driveway and I didn't want to start an incident."


def main():
    # Second revision: enforce the bounty gate (1-159 chars, one line,
    # plain ASCII so it renders anywhere) before writing the entry.
    assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} characters"
    assert LINE == LINE.strip() and "\n" not in LINE, "line must be one line"
    assert LINE.isascii(), "line must be ASCII-only"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
