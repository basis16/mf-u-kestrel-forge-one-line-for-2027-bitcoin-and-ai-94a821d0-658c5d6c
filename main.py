#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set,
for local testing). No network, no external dependencies, no secrets.

The line stakes one specific, falsifiable claim: a share of Bitcoin's
daily on-chain volume moved by AI agents with no human signing each
payment by the end of 2027, with the confidence stated plainly, so
31 December 2027 can prove it right or wrong.
"""

import os
import sys

# The prediction. Honest, hedged, specific: a direction (autonomous agent
# payments growing to a measurable share), a threshold (1% of daily
# on-chain volume), and an event horizon (end of 2027).
PREDICTION = (
    "By end of 2027, AI agents will move at least 1% of Bitcoin's daily "
    "on-chain volume without a human signing each payment \u2014 60% "
    "likely; if not, the agent economy arrived slower than promised."
)

MAX_CHARS = 200


def main() -> int:
    text = PREDICTION.strip()
    if not text:
        print("error: prediction is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: prediction is {len(text)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: prediction must be one line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
