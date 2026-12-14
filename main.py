import os
from pathlib import Path

LINE = "My 7 a.m. alarm rang, I mumbled 'wrong number,' and hung up on my own life until noon."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
