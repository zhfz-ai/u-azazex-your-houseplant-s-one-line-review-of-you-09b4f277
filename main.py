"""Write the houseplant's one-line review of its caretaker to entry.txt."""

import os
from pathlib import Path

REVIEW_LINE = (
    "Two stars: he bought a moisture meter to confirm I'm thirsty, "
    "then left us both to sit with the diagnosis."
)


def main() -> None:
    """Write REVIEW_LINE as the sole entry line, with a trailing newline."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(REVIEW_LINE + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
