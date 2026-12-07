"""One Line, One Excuse — entry program.

Writes a single funny sentence (one line, <= 200 characters) giving an
excuse for why a game studio has delayed its biggest game yet again,
to /output/entry.txt. Deterministic, stdlib only, no network, no reads
outside this repository.
"""

import os

ENTRY = (
    "We are delaying the game again because the final build is on a laptop "
    "our producer left in a taxi, and the driver has already beaten it "
    "twice and refuses to give it back."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
