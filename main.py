#!/usr/bin/env python3
"""Write one mosquito line to the grader's output directory."""

import os

# Revised for punch: drop the lead-in, keep the parallel turn.
LINE = (
    "3:04, perched on your snooze button, I bit your knuckle"
    "—nine more minutes, nine more courses."
)
assert 1 <= len(LINE) <= 100


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
