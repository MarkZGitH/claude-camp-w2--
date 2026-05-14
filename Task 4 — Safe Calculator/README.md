# Task 4: Safe Calculator

A simple expression-mode calculator that never crashes, built with plain Python. The main learning point of this exercise is **multi-layer exception handling** — catching all foreseeable errors and presenting friendly messages instead of stack traces.

## Features

- ✅ Expression-mode input: type `12 + 5` and press Enter
- ✅ Four operators: `+` `-` `*` `/` (with friendly aliases `×` `÷` `x`)
- ✅ Use `ans` for the previous result, e.g. `ans * 1.1`
- ✅ Session history with `history` command
- ✅ Smart number formatting:
  - Integers display without decimals (`8` not `8.0`)
  - Decimals limited to 6 places
  - Large numbers with thousand separators (`1,234,567`)
- ✅ Welcoming startup banner with usage hints
- ✅ Multiple quit aliases: `quit` / `exit` / `q` / `Ctrl+C` / `Ctrl+D`

## Exception Handling Highlights

This exercise demonstrates layered exception handling:

| Scenario | Behaviour |
|---|---|
| Divide by zero | `Error: Cannot divide by zero` |
| Non-numeric input (`abc + 3`) | `Error: Invalid number 'abc'` |
| Incomplete expression (`5 +`) | `Error: Incomplete expression. Try: 5 + 3` |
| Unsupported operator (`5 ^ 2`) | `Error: Unsupported operator '^'. Try + - * /` |
| Using `ans` before any calculation | `Error: No previous result yet.` |
| Empty input (just Enter) | Silently ignored |
| `Ctrl+C` mid-input | Graceful `Goodbye.` exit |
| Any unexpected exception | Caught by safety net, program continues |

## Commands

| Command | Action |
|---|---|
| `<expression>` | Evaluate (e.g. `12 + 5`) |
| `history` | Show all calculations from this session |
| `clear` | Clear the history |
| `help` | Show full help with examples |
| `quit` / `exit` / `q` | Exit the program |

## How to Run

Requires Python 3.6 or above. From this folder, run:

```bash
python3 calculator.py
```

No third-party dependencies. Pure standard library.

## Web Interface

This folder also contains `calculator.html` — a visual version using Apple's design language. All calculations happen in the browser; nothing is sent to any server.

**Usage**: Double-click the file to open it in any browser.

Bonus features in the web version:
- Apple-calculator-style large display with expression history line
- 5-key quick keypad (`+ − × ÷ ans`) for mobile-friendly typing
- Click any history entry to recall the expression
- Red error display state that never crashes the page
- "Used ans" tag appears under the result when ans was referenced

## File List

| File | Description |
|---|---|
| `calculator.py` | Python command-line version |
| `calculator.html` | HTML visual interface (Apple design style) |
| `README.md` | This file |