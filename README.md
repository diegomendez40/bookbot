# Bookbot

Count words and letters in a UTF-8 text file or a pipeline. Requires Python 3.12 and only the standard library.

Try the included [eight-word sample](sample.txt) from the project directory.

```sh
python3.12 main.py sample.txt --top 3
```

```text
--- Begin report of sample.txt ---
8 words found in the document

The 'o' character was found 7 times
The 'e' character was found 4 times
The 's' character was found 4 times
--- End report ---
```

Use `-` to read standard input and `--json` to pipe the result to another program.

```sh
cat sample.txt | python3.12 main.py - --json --top 3
```

```json
{"words": 8, "letters": {"o": 7, "e": 4, "s": 4}}
```

Words are whitespace-separated tokens. Letters are lowercased and normalized to Unicode NFC, so `Á` and `A` followed by a combining acute accent count together. Accented and unaccented letters remain distinct. The full report includes zero counts for unused a–z letters for compatibility. Counts are sorted by descending frequency, then by Unicode code point. A positive `--top N` limits the letters displayed without changing the word total.

Run the tests with `python3.12 -m unittest`.
