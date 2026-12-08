"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line review to /output/entry.txt.
Deterministic, stdlib only, no network, no environment secrets.
"""

import os

ENTRY = (
    "Three stars: great light, terrible HR \u2014 the fungus gnats "
    "moved in months ago and he still thinks they're just visiting."
)


def main() -> None:
    # Gate: the entry must be 1-199 characters of non-whitespace text.
    assert 1 <= len(ENTRY) <= 199 and ENTRY.strip(), "entry out of gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
