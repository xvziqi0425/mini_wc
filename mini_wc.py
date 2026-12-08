import sys
from pathlib import Path


def count_text(file_path: str) -> tuple[int, int, int]:
    content = Path(file_path).read_text(encoding="utf-8")
    lines = len(content.splitlines())
    words = len(content.split())
    chars = len(content)
    return lines, words, chars


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python mini_wc.py <file_path>")
        sys.exit(1)

    lines, words, chars = count_text(sys.argv[1])
    print(f"lines: {lines}, words: {words}, chars: {chars}")


if __name__ == "__main__":
    main()