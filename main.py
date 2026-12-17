# SPDX-License-Identifier: MIT
"""The Pillow's Alibi: one funny line, spoken by the pillow."""

import os

LINE = (
    "Your Honor, after six years of drool, "
    "I held his head hostage for twenty minutes. Call it even."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
