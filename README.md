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
- Flask 
- SQLite (Planned)
- Postman (Planned)

## Features Built So Far
- JSON REST API routes: GET /lists, POST /lists, GET /lists/<id>, PATCH /items/<id>/toggle
- Browser dashboard (/) showing all lists, completion counts, and a form to create new lists 
- Single-list view page displaying tasks, status (Done / Not Done), and progress counts
- Shared helper functions (validate_list_name, count_completed_items) reused across API and HTML routes
- 

## How to Run (Current)
### Python To-Do List Program (sample)
```bash
python todo_item.py
```
### Flask Application
```bash
python app.py
```
