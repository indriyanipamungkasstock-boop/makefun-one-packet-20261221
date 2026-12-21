#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes ONE sentence (1-180 chars) to /output/entry.txt: the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl. Judged on deliciousness first, then practicality
for a home cook, then vivid sensory detail.

Deterministic: the same bytes on every run. No network, no randomness,
stdlib only (Python 3.13).
"""

import os

# One upgrade only: a jammy six-minute egg. Cheap, six minutes, one pot,
# and the yolk does the work of a sauce - richness, salt, silk.
SENTENCE = (
    "Drop in a jammy six-minute egg and watch its golden yolk melt into "
    "the salty broth, turning a 50-cent packet into a bowl that tastes "
    "like it came from a late-night Tokyo ramen bar."
)


def main() -> None:
    text = SENTENCE.strip()
    assert text.count(".") == 1, "must be exactly one sentence"
    assert 1 <= len(text) <= 180, f"sentence is {len(text)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
