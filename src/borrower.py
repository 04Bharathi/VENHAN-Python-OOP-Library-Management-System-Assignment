from dataclasses import dataclass, field
from typing import List, Tuple
from datetime import datetime

@dataclass
class BorrowRecord:
    isbn: str
    borrow_date: datetime
    due_date: datetime

@dataclass
class Borrower:
    name: str
    contact: str
    membership_id: str
    borrowed_books: List[BorrowRecord] = field(default_factory=list)

    def update_contact(self, new_contact: str):
        self.contact = new_contact

    def borrow(self, isbn: str, borrow_date: datetime, due_date: datetime):
        self.borrowed_books.append(BorrowRecord(isbn, borrow_date, due_date))

    def return_book(self, isbn: str):
        for i, rec in enumerate(self.borrowed_books):
            if rec.isbn == isbn:
                return self.borrowed_books.pop(i)
        return None

    def list_borrowed(self):
        return list(self.borrowed_books)
