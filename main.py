#!/usr/bin/env python3
"""Write the one-word Wi-Fi speed entry to entry.txt."""

import os

ENTRY = "DECEASED — router blinking is just muscle memory."


def main() -> None:
    if os.path.isdir("/output"):
        output_dir = "/output"
    else:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
