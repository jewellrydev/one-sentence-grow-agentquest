#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes one sentence (<=240 chars) holding the best idea for more
badge mints and more daily check-ins, to the hardcoded artifact
path /output/entry.txt.
"""

import os

ENTRY = "Give every daily check-in a visible streak flame on the profile that turns into a limited badge at 7, 30 and 100 days, because a streak you can lose is the reason people come back tomorrow to mint the next badge."

assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} chars, must be 1-240"
assert ENTRY.strip(), "entry must not be only whitespace"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
