"""Write the make.fun one-line entry: a noodle packet's Yelp review of a late night.

The output path can be redirected with MAKEFUN_OUTPUT_DIR, which defaults to
/output so the competition harness finds /output/entry.txt.
"""

import os
from pathlib import Path

# Chosen line: 158 characters, UTF-8, written verbatim with no trailing newline.
ENTRY_LINE = (
    "★★☆☆☆ Third packet this week, boiled in the unwashed coffee mug at "
    "2:13am over an essay due at nine. I came with seasoning, not a "
    "five-year plan for his life."
)

OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"


def main() -> None:
    """Create the output directory if needed and write entry.txt."""
    output_dir = Path(os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
