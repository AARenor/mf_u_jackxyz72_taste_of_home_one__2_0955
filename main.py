"""Write one home-recipe line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = (
    "Grilled cheese goes in the same pan I fried the bacon in, no wiping it out. "
    "My father said a clean pan is a stranger's pan."
)


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    path = Path(output_dir())
    path.mkdir(parents=True, exist_ok=True)
    (path / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
