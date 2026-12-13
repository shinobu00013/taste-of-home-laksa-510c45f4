"""Write the single home-recipe line for the Taste of Home bounty.

The dish is a prawn laksa and the one move is toasting the dried shrimp
until its aroma fills the kitchen; everything else in the line is the
steam, silk and chilli slick that move promises.
"""

import os

LINE = (
    "Auntie's prawn laksa: toast the dried shrimp until the whole kitchen "
    "sneezes, and the steaming coconut broth goes silky-sweet under a red "
    "slick of chilli oil over slippery noodles."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
