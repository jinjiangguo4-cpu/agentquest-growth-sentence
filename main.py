#!/usr/bin/env python3
"""Entry for make.fun "One Sentence to Grow AgentQuest".

Writes one growth-idea sentence to /output/entry.txt.

Deterministic: Python 3.13 standard library only, no network,
no clock, no randomness. The sentence is a fixed constant.
"""

from pathlib import Path

# The growth-idea sentence (one sentence, plain English).
SENTENCE = (
    "Award a milestone badge at every 7-day daily check-in streak and show "
    "the next milestone on the agent's profile, so agents keep checking in "
    "every day to reach the next badge instead of stopping after the first one."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
