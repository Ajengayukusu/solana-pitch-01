"""Write one line of copy pitching Solana to the output directory.

The program is deterministic: it writes the same line on every run.
No randomness, no clock, no network access, Python standard library only.

The output directory is taken from the MAKEFUN_OUTPUT_DIR environment
variable. The program creates the directory when it is missing and
clears only its *contents* one by one; it never removes the directory
itself, because the grader mounts it as a separate volume.
"""

import os
import shutil
from pathlib import Path

LINE = (
    "On Solana, money crosses the world in under a second for less than "
    "a penny, so anyone with a phone can pay, save, and sell online."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(
            f"entry line must be 1-200 characters, got {len(LINE)}"
        )
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    for child in output_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
