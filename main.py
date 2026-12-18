"""Write the make.fun entry: the excuse your umbrella gave for vanishing."""

import os

ENTRY = (
    "I'm not lost, I'm in hiding: a gust flipped me inside out at the bus stop "
    "and flashed all eight ribs at the 8:14 crowd, and someone from your "
    "office filmed it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
