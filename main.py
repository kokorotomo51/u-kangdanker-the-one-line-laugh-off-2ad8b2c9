#!/usr/bin/env python3
"""One-line laugh-off entry: write a single funny line to /output/entry.txt.

Runs offline on stock Python 3; no third-party packages, no network, no
input files. The output is one line of UTF-8 text with no trailing
newline, inside the competition's 1-200 character gate.

The line is written to land on its own: a setup that sounds like ordinary
health advice, then a last clause that reframes it. Every word earns its
place, and nothing outside the line is needed to get the joke.
"""

import os

# The whole entry: one fixed line, identical on every run. It is written
# exactly as shown, with no trailing newline, so the file holds only the
# line itself.
LINE = "My doctor said drink more water, so now I cry in the shower — hydration and therapy in one."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
