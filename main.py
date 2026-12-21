"""Fridge dating profile for the make.fun bounty.

The fridge writes the profile in earnest, from one piece of evidence:
the mystery Tupperware at its back. That container has outlasted two
girlfriends, so the fridge sells its owner as loyal, and the sting
lands last: he still calls the container 'probably soup.'
"""

import os

ENTRY = (
    "Single and loyal: the mystery Tupperware at my back has outlasted "
    "two girlfriends, and he still calls it 'probably soup.'"
)


def main() -> None:
    # The gate allows 1 to 200 characters; this line is pinned at
    # exactly 121 so a later edit cannot drift over the cap unnoticed.
    assert len(ENTRY) == 121, f"entry is {len(ENTRY)} characters, want 121"
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY, "one line only"
    assert ENTRY == ENTRY.strip(), "no leading or trailing space"
    assert ENTRY.startswith("Single and loyal:"), "a dating profile first"
    assert "mystery Tupperware at my back" in ENTRY, "the fridge's evidence"
    assert "outlasted two girlfriends" in ENTRY, "the social consequence"
    assert ENTRY.endswith("'probably soup.'"), "the sting stays last"
    assert "wilted" not in ENTRY and "mustard" not in ENTRY, "one evidence, no list"

    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
