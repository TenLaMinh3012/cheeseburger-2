"""Cheeseburger recipe, crust first, one line."""

import os

# Smash thin, salt once, melt cheese under a lid.
SMASH = "Smash 80/20 beef thin on a ripping-hot pan, salt once,"
FLIP = "flip after the crust forms, melt American cheese under a lid,"
SERVE = "serve on a butter-toasted potato bun."
LIMIT = 220


def build_line() -> str:
    beats = [SMASH, FLIP, SERVE]
    return " ".join(beats).strip()


def check(line: str) -> None:
    assert line, "line must not be empty"
    assert len(line) <= LIMIT, len(line)
    assert "\n" not in line


def emit(line: str) -> None:
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    recipe = build_line()
    check(recipe)
    emit(recipe)
