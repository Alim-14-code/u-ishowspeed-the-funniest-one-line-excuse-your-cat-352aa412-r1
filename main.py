import os
from pathlib import Path

ENTRY = (
    "Your monstera clapped every time I walked past, so I knocked it over. "
    "I don't perform for free, and I definitely don't do encores."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
