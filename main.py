"""Your Game Character's One-Line Yelp Review of How You Play."""

import os

LINE = (
    "★☆☆☆☆ Heals me at 98% health, then faces the boss at 2% "
    "saving his last potion for later. Later is my funeral."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
