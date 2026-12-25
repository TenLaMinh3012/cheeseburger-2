"""A one-line cheeseburger recipe."""

import os

TEXT = (
    "Smash 80/20 beef thin on a ripping-hot pan, salt once, flip after "
    "the crust forms, melt American cheese under a lid, serve on a butter-toasted potato bun."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 220, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
