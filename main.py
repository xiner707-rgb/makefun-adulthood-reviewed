import os
from pathlib import Path

ENTRY = "★☆☆☆☆ One star: adulthood bills me daily surprise fees, came with no manual, support never answers, and my knees expired right with the warranty."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
