# Task 3: To-Do List Manager

A simple task tracker with JSON file persistence, built with plain Python. The main learning point of this exercise is **exception handling in practice**.

## Features

- ✅ Add to-dos with priority (High/Medium/Low) and optional due date
- ✅ Mark tasks as done; toggle Pending/Done freely
- ✅ Delete tasks permanently (with confirmation)
- ✅ View with three filters: Pending only / Done only / All
- ✅ Auto-sort by priority, then by due date (earliest first)
- ✅ Overdue indicator: pending tasks past their due date are marked `OVERDUE`
- ✅ Auto-save to `todos.json`; auto-load on next launch
- ✅ Friendly error handling: never crashes on missing or corrupted data

## Exception Handling Highlights

This exercise demonstrates real-world exception handling:

| Scenario | Behaviour |
|---|---|
| `todos.json` does not exist | Start with empty list silently (first-time use) |
| `todos.json` is corrupted | Back up as `todos.json.broken`, then start fresh — user data is **never silently overwritten** |
| Non-numeric ID input | Friendly message, return to menu |
| ID not found | Friendly message |
| Already-done task marked again | Friendly message |
| Disk write fails | Warning shown, program continues |

## Fields

| Field | Description |
|---|---|
| id | Auto-incrementing (largest + 1, never reused) |
| content | Task description |
| priority | High / Medium / Low (default Medium) |
| due_date | Optional, YYYY-MM-DD format |
| status | Pending / Done |
| created_at | Auto-recorded on creation |
| completed_at | Auto-recorded when marked done |

## How to Run

Requires Python 3.6 or above. From this folder, run:

```bash
python3 todo_manager.py
```

No third-party dependencies. Pure standard library (`json`, `os`, `datetime`).

## Web Interface

This folder also contains `todo_manager.html` — a visual version using Apple's design language. Data is stored in browser localStorage; nothing is sent to any server.

**Usage**: Double-click the file to open it in any browser.

Bonus features in the web version:
- Apple-style circular checkbox (Reminders/iOS Mail look)
- Live count badges on filter tabs
- Three stat cards (Pending / Overdue / Done)
- Strikethrough effect on completed items
- Coloured priority and overdue tags

## File List

| File | Description |
|---|---|
| `todo_manager.py` | Python command-line version |
| `todo_manager.html` | HTML visual interface (Apple design style) |
| `README.md` | This file |