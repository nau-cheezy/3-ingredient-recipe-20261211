#!/usr/bin/env python3
"""Write the 3-ingredient recipe line to /output/entry.txt (no trailing newline)."""

import os

# Why the cold pan works: starting skin-down in a cold pan lets the fat
# render out slowly instead of seizing, so the skin turns deeply crisp
# instead of burning. Leave the thighs untouched — moving them tears the
# skin before it can crackle. Honey and soy finish the glaze in the pan.

LINE = "Sear chicken thighs skin-down in a cold pan with honey and soy, untouched till the skin crackles \u2014 sticky, salty-sweet, tastes like a $35 bistro main."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
