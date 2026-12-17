"""Write the make.fun entry: the excuse your umbrella gave for vanishing."""

import os

ENTRY = (
    "I'm not lost. I've left you for a man on the 8:14 who gives me a little "
    "shake before he closes me. I didn't know it could be like this."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
