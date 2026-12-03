#!/usr/bin/env python3
"""The One Percent Excuse: a laptop's deadpan resignation at 1% battery."""

import os

# The laptop has been keeping score: 47 tabs, a meeting that should
# have been an email, and a charger left behind in another city.
LINE = (
    "I carried 47 tabs through a two-hour meeting that should have been "
    "an email while my charger holidayed in Surabaya, so this last 1% "
    "is my resignation."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
