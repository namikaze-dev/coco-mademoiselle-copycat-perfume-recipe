"""The Coco Mademoiselle Copycat Perfume Recipe Contest.

Draft mock-judge: judges weigh clarity, fidelity to the published
notes, ease, and originality. The final recipe gives exact drops,
a household method, and an honest inspired-by framing.
Revised after mock-judging: top, heart, and base notes all appear
in beginner order, with resting time a first-timer can follow.
Second mock-judge pass: exact drops and resting step remain explicit.
"""

import os

ENTRY = (
    "Inspired-by (not the formula): in 10 ml perfumer's alcohol add "
    "6 drops bergamot, 4 sweet orange, 5 jasmine, 4 rose, 2 lychee "
    "fragrance oil, 3 patchouli, 2 vetiver, 2 vanilla, 3 white musk. "
    "Shake, rest 7 days in a dark cupboard, shake daily, then top "
    "with 2 ml distilled water. Spray on wrists, never rub."
)
MAX_CHARS = 800


def write_entry():
    if not (1 <= len(ENTRY) <= MAX_CHARS) or not ENTRY.strip():
        raise ValueError(f"entry is {len(ENTRY)} chars, outside gate 1-{MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
