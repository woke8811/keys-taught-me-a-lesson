#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Writes one excuse line (<= 200 chars) to /output/entry.txt that
stands alone and lands on first read.
"""
import os

LINE = (
    "Sorry I'm late - my keys hid in yesterday's coat to teach me a "
    "lesson about planning, and the lesson ran long."
)
CAP = 200

# Revision guard: the excuse stands alone in one line with no setup
# and no explaining afterwards, exactly as the brief asks.
assert "\n" not in LINE, "excuse must stay a single line"
assert LINE.strip() == LINE, "no padding around the excuse"
assert LINE.startswith("Sorry I'm late"), "open with the apology"


def main():
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
