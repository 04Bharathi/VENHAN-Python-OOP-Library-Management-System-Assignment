# library-management-python

Simple, beginner-friendly console-based Library Management System using Python OOP.

## Features implemented
- Book management: add, update, remove, list, search (by title, author, genre)
- Borrower management: add, update, remove, list
- Borrow and return books with due-date logic (14 days)
- Borrower records with overdue detection
- In-memory storage using Python lists (no external DB or dependencies)

## Project structure
```
library-management-python/
├── src/
│   ├── book.py
│   ├── borrower.py
│   ├── library.py
├── main.py
├── README.md
└── .gitignore
```

## Requirements
- Python 3.8+

## How to run
1. Open terminal in project root.
2. Run:
   ```
   python main.py
   ```
   The program starts with a sample dataset (two books, two borrowers) for quick testing.
3. Use the menu to add/update/remove books and borrowers, borrow/return books, and view borrower records.

## Notes for assignment submission
- The app uses in-memory storage as required by the assignment (no database).
- You can extend it to persist data (e.g., write to JSON) if you want saving between runs.
- To push to GitHub:
  ```
  git init
  git add .
  git commit -m "Initial commit - VENHAN Python implementation"
  git branch -M main
  git remote add origin <your-repo-url>
  git push -u origin main
  ```
