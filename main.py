"""Write the make.fun entry: the excuse your umbrella gave for vanishing."""

import os

ENTRY = (
    "I wasn't leaving you, I was blown inside out, and from in there it "
    "honestly looked like you were leaving me."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
