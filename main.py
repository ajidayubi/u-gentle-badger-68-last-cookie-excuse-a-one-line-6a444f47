"""Write the last-cookie excuse line to the grader's output file."""

import os
from pathlib import Path

ENTRY = (
    "It looked abandoned, so I adopted the last cookie immediately — "
    "through my mouth, before Santa filed the paperwork."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 120 characters, a single line.
    assert 1 <= len(ENTRY) <= 120
    assert "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
