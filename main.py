# printer-excuse-01 entry (Python 3.13, standard library only):
# writes one fixed line, the funniest excuse for why the printer
# never works exactly when you need it most, to /output/entry.txt.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
#
# The gate takes UTF-8 text of 1 to 160 characters that is not only white
# space, and the judge reads exactly the bytes written, so the line is
# written with no trailing line end.

import os
from pathlib import Path

LINE = (
    "It printed 40 pages of memes this morning without blinking "
    "\u2014 but the one page my job depends on? Suddenly it can't read."
)


def main() -> None:
    # The gate takes 1 to 160 characters: refuse to write a line that
    # could never be judged instead of shipping it silently.
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    assert LINE.strip(), "entry must not be only white space"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")
    # Read back what was written: the judge reads exactly these bytes,
    # so refuse a silent partial write instead of shipping it.
    assert entry_path.read_text(encoding="utf-8") == LINE, (
        "entry.txt round-trip mismatch"
    )


if __name__ == "__main__":
    main()
