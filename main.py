import os
from pathlib import Path


EXCUSE = "My calendar confidently sent me to yesterday's meeting, so I arrived punctually twenty-four hours too late."


def main() -> None:
    """Write the excuse to entry.txt under OUTPUT_DIR (default: /output)."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
