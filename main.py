"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse."""

from pathlib import Path

# The bus speaks for itself, in one sentence.
ENTRY = "Yesterday the route inspector wrote my driver up for stopping at unlisted stops, so today I followed the rules perfectly and sailed straight past his, saluting."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Exact entry text, UTF-8, no extra trailing newline.
    output_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
