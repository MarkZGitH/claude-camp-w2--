# Task 2: Word Frequency Counter

A simple English text analysis tool that counts word frequencies, built with plain Python.

## Features

- ✅ Two input methods: direct text entry or read from a `.txt` file
- ✅ Automatic cleaning: lowercase conversion, punctuation removal, whitespace splitting
- ✅ Stop word filtering: 50 common English stop words (the, a, is, and, of...) can be toggled on/off
- ✅ Top 10 results: ranked by frequency with count and percentage
- ✅ Summary statistics: total words, unique words, average word length
- ✅ Friendly error handling: never crashes on bad input

## How to Run

Requires Python 3.6 or above. From this folder, run:

```bash
python3 word_counter.py
```

No third-party dependencies. Pure standard library.

## Web Interface

This folder also contains `word_counter.html` — a visual version using Apple's design language. All analysis runs in your browser; no data is sent to any server.

**Usage**: Double-click the file to open it in any browser.

Bonus features in the web version:
- Drag-and-drop file upload
- Horizontal bar chart overlay on Top 10 words
- iOS-style toggle switch for stop word filter

## File List

| File | Description |
|---|---|
| `word_counter.py` | Python command-line version |
| `word_counter.html` | HTML visual interface (Apple design style) |
| `README.md` | This file |

## Notes

- Only English text is supported. For Word or PDF files, save as plain text (`.txt`) first
- Numbers and tokens containing digits are excluded from counts
- Percentage is calculated based on total word count (before stop word filtering), reflecting the true composition of the source text