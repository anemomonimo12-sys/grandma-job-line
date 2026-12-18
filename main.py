"""Explain Your Job to Grandma in One Line - make.fun entry.

Writes the one-sentence entry to /output/entry.txt.
"""

import os


def build_entry() -> str:
    """Return the one-line grandma explanation of being an influencer.

    The joke works because it translates a vague modern job title into
    concrete, old-fashioned terms a grandma would picture instantly:
    getting paid to hold soap on camera, plus the absurd pride of
    acting as if washing itself were a personal invention. It stays
    a single sentence, well under the 25-word / 200-char gate.
    """
    return (
        "Grandma, I'm an influencer: companies pay me to hold their soap "
        "on camera and act like I invented washing."
    )


ENTRY = build_entry()


def check_entry(entry: str) -> None:
    """Assert the entry satisfies the competition gate before writing.

    Gate: UTF-8 text, 1-200 characters, one sentence, at most 25 words.
    Failing loudly here is better than silently writing a bad entry.
    """
    assert 1 <= len(entry) <= 200, f"entry length {len(entry)} out of 1-200"
    assert len(entry.split()) <= 25, f"entry has {len(entry.split())} words > 25"
    assert "\n" not in entry, "entry must be a single line"
    assert entry.endswith("."), "entry should end as one complete sentence"


def main() -> None:
    check_entry(ENTRY)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
