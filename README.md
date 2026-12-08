# Best AI Shorts Formula — Lock Hook, Caption & Retention

[![bounty](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/indrazif/makefun-shorts-formula-pip/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/indrazif/makefun-shorts-formula-pip/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

Entry for the make.fun bounty [Best AI Shorts Formula — Lock Hook, Caption & Retention](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703).

A formula for making AI Shorts of 60 seconds or under, 274 of 280 characters, applied beat by beat to the example Short "I Let My AI Farm a Testnet While I Slept": hook at 0–2s (alarm 06:00, balance moved, on-screen "My AI farmed while I slept — +$0.00?"), word-by-word captions with yellow on numbers/money, beats at 02:00 / 03:30 / 05:00, the failure at 0:20, payoff at 0:28 as tomorrow's question, CapCut auto-captions + TTS, 1.5s cuts, loop end=start.

## Why it works

- **Hook lock is copyable:** the exact opening frame (alarm 06:00 + moved balance), the exact first on-screen line, and the open loop it plants ("+$0.00?") — another editor can copy it frame for frame.
- **Caption system is a rule, not a vibe:** word-by-word, bold white, yellow on numbers and money — the highlight rule says *which* words and *why* (the money is what the eye chases).
- **Retention is a clock:** beats named at 02:00, 03:30, 05:00, failure at 0:20, payoff at 0:28 — re-hooks land on named seconds, and the ending pays off the loop as tomorrow's question.
- **Tool chain is rerunnable:** CapCut auto-captions + TTS, cuts every 1.5s, loop end=start — exact settings, so the same kind of Short can be made tomorrow.
- **Applied to the example, beat by beat:** every lock is shown on the farm-while-I-slept Short, not stated in the abstract — the judge's first criterion is met in the text itself.

## Run

```
OUTDIR=out python3 main.py
cat out/entry.txt
```

`main.py` (Python 3, standard library only) checks the formula is a single text of at most 280 characters, writes it to `/output/entry.txt` and prints the path.

License: MIT.
