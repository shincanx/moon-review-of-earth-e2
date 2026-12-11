"""One-line review of Earth, in the Moon's voice, after four billion years."""

import os

TEXT = "Review: gorgeous tides, excellent eclipses; tenant keeps leaving lights on, satellites out, and complaints about my phases."
assert len(TEXT) <= 140 and "\n" not in TEXT


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
