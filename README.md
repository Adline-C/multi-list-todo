# multi-list-todo
## About
A Flask web application where users manage several independent To-Do lists. Each list holds its own items.
## Status
- Flask Web Application (Work in Progress)
- Practice Python Problems (Done)
## Tools
- Python 3.11
- Git
- Github
- VS Code
- Flask (Planned)
- SQLite (Planned)
- Postman (Planned)

## Features Built So Far
- `TodoItem` class with name, priority (`low`, `medium`, `high`), and done/not-done toggle
- `TodoList` class to add, remove (case-insensitive), display unfinished items, and track progress
- Input validation with `ValueError` for blank or too-long names and invalid priorities

## How to Run (Current)
```bash
python todo_item.py
