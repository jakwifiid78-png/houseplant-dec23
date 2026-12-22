#!/usr/bin/env python3
"""Your Houseplant Writes Your Performance Review.

Reasoning: the strongest version reads like a real appraisal note --
a rating first ("Needs Improvement"), then evidence in corporate
vocabulary. Watering "like a rumour" (heard about, never seen),
turning the plant to face a wall (light placement failure), and
rebranding a yellow leaf as "autumnal branding" (management spin on
neglect) give three escalating charges, each plant-specific. One line,
under the 200-character gate.
"""
import os

# Structure: appraisal rating, then three documented performance failures.
LINE = (
    "Rating: Needs Improvement - waters me like a rumour, turns me to "
    "face a wall, calls my yellow leaf 'autumnal branding'."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
