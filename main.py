#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention: a formula for
making AI Shorts of 60 seconds or under that another creator could rerun
the next day. It names the hook template for the first two seconds (the
exact opening frame, the first spoken or on-screen line, and the open loop
it plants), the caption system (word-by-word, font and placement, which
words get highlighted and why), and the retention structure (a
second-by-second beat map, where the re-hooks land, and an ending that
pays off the loop), plus the tool chain and exact settings — applied beat
by beat to the example Short "I Let My AI Farm a Testnet While I Slept".

Writes the formula (1..280 characters, one text) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR or OUTDIR overrides the folder for local runs.
"""
import os
import sys
from pathlib import Path

LIMIT = 280

# Every lock is a setting, not a slogan: the hook names the exact frame
# and on-screen line, the captions name the font treatment and the
# highlight rule, the beats name the clock times, and the tool chain names
# the app and the cut length — so another editor can rerun it tomorrow.
# The four locks, as constants, so the formula and the checks below can
# never drift apart silently. Example Short beats: alarm 06:00, agent
# moves at 02:00 / 03:30 / 05:00, the one thing that went wrong at 0:20,
# payoff at 0:28 = tomorrow's question.
ALARM = "06:00"          # opening frame: phone alarm at 06:00
AGENT_MOVES = ("02:00", "03:30", "05:00")  # what the agent did, one line each
FAIL_AT = "0:20"         # the one thing that went wrong
PAYOFF_AT = "0:28"       # final beat: the balance now, tomorrow's question

LINE = (
    "Hook 0-2s: alarm 06:00 + balance moved, on-screen 'My AI farmed "
    "while I slept — +$0.00?'. Captions: word-by-word, bold white, yellow "
    "on numbers/money. Beats: 02:00, 03:30, 05:00, fail 0:20, payoff 0:28 "
    "= tomorrow's question. CapCut auto-caps + TTS, cut 1.5s, loop "
    "end=start."
)


def _facts_match_line() -> bool:
    """The constants above must be the facts the formula actually states."""
    return (
        ALARM in LINE
        and all(m in LINE for m in AGENT_MOVES)
        and FAIL_AT in LINE
        and PAYOFF_AT in LINE
        and "Hook" in LINE
        and "Captions" in LINE
        and "Beats" in LINE
        and "CapCut" in LINE
        and "loop" in LINE
    )


def main() -> None:
    if not _facts_match_line():
        sys.exit("entry text no longer matches the stated facts")
    if not LINE.strip() or len(LINE) > LIMIT or "\n" in LINE:
        sys.exit(f"text must be one text of 1..{LIMIT} characters, got {len(LINE)}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
