#!/usr/bin/env python3
import os
from pathlib import Path

TEXT = "★★★☆☆: He snores through my 3 a.m. floor patrol, drops one meatball under the stove every Friday, and calls it an accident. Five stars for the meatball; I deducted two to keep him trying."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(TEXT + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
