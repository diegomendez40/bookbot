import argparse


def analyze(text):
    counts = dict.fromkeys("abcdefghijklmnopqrstuvwxyz", 0)
    for letter in text.lower():
        if letter in counts:
            counts[letter] += 1
    return len(text.split()), counts


def main():
    parser = argparse.ArgumentParser(description="Count words and letters in a book.")
    parser.add_argument("path", help="UTF-8 text file")
    args = parser.parse_args()
    try:
        with open(args.path, encoding="utf-8") as book:
            text = book.read()
    except (OSError, UnicodeError) as error:
        parser.error(f"{args.path}: {error}")

    words, counts = analyze(text)
    print(f"--- Begin report of {args.path} ---")
    print(f"{words} words found in the document")
    print()
    for letter, count in sorted(counts.items(), key=lambda pair: -pair[1]):
        print(f"The '{letter}' character was found {count} times")
    print("--- End report ---")


if __name__ == "__main__":
    main()
