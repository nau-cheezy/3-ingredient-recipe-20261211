#!/usr/bin/env python3
"""Write the 3-ingredient recipe line to /output/entry.txt (no trailing newline)."""

import os

LINE = "Sear chicken thighs skin-down in a cold pan with honey and soy, untouched till the skin crackles \u2014 sticky, salty-sweet, tastes like a $35 bistro main."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
