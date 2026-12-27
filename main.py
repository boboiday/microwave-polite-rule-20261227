#!/usr/bin/env python3
"""Write one polite rule for the shared office microwave."""

from pathlib import Path

RULE = "Dearest colleagues, please take reheated fish home by Friday, before it becomes our mascot and starts attending meetings."


def main() -> None:
    assert 1 <= len(RULE) <= 160, "rule must be 1-160 characters"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RULE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
