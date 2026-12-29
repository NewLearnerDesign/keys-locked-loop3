import os
from pathlib import Path

SENTENCE = (
    "Sorry, I was napping in your coat pocket under the grocery receipt, "
    "secretly hoping the spare key under the mat would take my shift, "
    "when the latch clicked shut."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
