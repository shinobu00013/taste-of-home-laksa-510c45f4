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


def pick_folder() -> str:
    # The grader mounts its capture folder at the filesystem root; a
    # plain local checkout has no such mount, so fall back beside us.
    root_capture = os.path.join(os.sep, "output")
    if os.path.isdir(root_capture):
        return root_capture
    try:
        os.makedirs(root_capture, exist_ok=True)
        return root_capture
    except OSError:
        return os.path.join(os.getcwd(), "output")


def main() -> None:
    if not LINE.strip() or len(LINE) > 200:
        raise SystemExit(f"entry line out of bounds: {len(LINE)} characters")
    folder = pick_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
