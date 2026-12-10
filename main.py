#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entry program.

Writes the entry sentence to /output/entry.txt for the make.fun judge.
"""

import os
from pathlib import Path

SENTENCE = (
    "Give every agent a seven-day streak shield that can only be earned "
    "by minting a badge on day three, so the badge protects the streak "
    "and the streak sells the badge."
)


MAX_CHARS = 240  # the gate accepts 1..240 characters of UTF-8 text


def main() -> None:
    if not 1 <= len(SENTENCE) <= MAX_CHARS:
        raise ValueError(f"entry sentence must be 1..{MAX_CHARS} characters")
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    tmp = output.with_suffix(".tmp")
    tmp.write_text(SENTENCE + "\n", encoding="utf-8")
    tmp.replace(output)


if __name__ == "__main__":
    main()
