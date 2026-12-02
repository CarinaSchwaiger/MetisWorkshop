import re


def count_words(text: str) -> dict[str, int]:
    """Count word frequencies in a block of text (case-insensitive)."""
    words = re.findall(r"[a-zA-Z0-9']+", text.lower())
    counts: dict[str, int] = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def main() -> None:
    sample = "Git tracks changes. Git helps teams collaborate without overwriting changes."
    frequencies = count_words(sample)
    for word, count in sorted(frequencies.items()):
        print(f"{word}: {count}")


if __name__ == "__main__":
    main()