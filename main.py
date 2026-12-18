"""Write the make.fun entry: the excuse your umbrella gave for vanishing."""

import os

ENTRY = (
    "I'm not lost, I'm lying low: a gust blew me inside out at the bus stop, "
    "flashed all eight of my ribs at the 8:14 queue, and Brenda from Accounts "
    "got it on video."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
