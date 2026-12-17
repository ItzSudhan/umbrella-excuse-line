"""Write the make.fun entry: the excuse your umbrella gave for vanishing."""

import os

ENTRY = (
    "Don't wait up: I'm in Lisbon telling everyone I'm a parasol, because "
    "nine years of only being opened on your worst days does something to a "
    "fellow."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
