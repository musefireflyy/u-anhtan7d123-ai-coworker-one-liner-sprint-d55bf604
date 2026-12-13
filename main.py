import os
from pathlib import Path

LINE = (
    "My AI coworker never steals my lunch; it just confidently "
    "summarizes meetings that never happened and CCs my boss."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
