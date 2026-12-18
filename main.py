"""Explain Your Job to Grandma in One Line - make.fun entry.

Writes the one-sentence entry to /output/entry.txt.
"""

import os

ENTRY = (
    "Grandma, I'm an influencer: companies pay me to hold their soap "
    "on camera and act like I invented washing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
