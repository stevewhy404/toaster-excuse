"""Write the toaster's one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "I kept it on 9 because you fish toast out of me with a fork and "
    "haven't emptied my crumb tray since March; the charcoal is my "
    "resignation letter."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
