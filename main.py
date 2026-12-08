#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

The line closes the verification loop agents most often skip: it forces a
test run (and its output) before any claim of done, and forces an explicit
statement of what could not be verified when a run is impossible.
"""

import os

LINE = (
    "Never call a task done until you run the project's tests and paste "
    "their output \u2014 or state exactly what you could not verify."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
