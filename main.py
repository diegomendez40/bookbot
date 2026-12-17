import argparse
import json
import sys
import unicodedata
from contextlib import nullcontext
from collections import Counter


def analyze(lines):
    words = 0
    counts = Counter(dict.fromkeys("abcdefghijklmnopqrstuvwxyz", 0))
    for line in lines:
        words += len(line.split())
        normalized = unicodedata.normalize("NFC", line.lower())
        counts.update(letter for letter in normalized if letter.isalpha())
    return words, counts


def main():
    parser = argparse.ArgumentParser(description="Count words and letters in a book.")
    parser.add_argument("path", help="UTF-8 text file or - for stdin")
    parser.add_argument("--json", action="store_true", help="write a JSON report")
    parser.add_argument("--top", type=int, metavar="N", help="show the N most frequent letters")
    args = parser.parse_args()
    if args.top is not None and args.top < 1:
        parser.error("--top must be a positive integer")
    try:
        source = nullcontext(sys.stdin) if args.path == "-" else open(args.path, encoding="utf-8")
        with source as book:
            words, counts = analyze(book)
    except (OSError, UnicodeError) as error:
        parser.error(f"{args.path}: {error}")

    ranked = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:args.top]
    if args.json:
        print(json.dumps({"words": words, "letters": dict(ranked)}, ensure_ascii=False))
        return

    print(f"--- Begin report of {args.path} ---")
    print(f"{words} words found in the document")
    print()
    for letter, count in ranked:
        print(f"The '{letter}' character was found {count} times")
    print("--- End report ---")


if __name__ == "__main__":
    main()
