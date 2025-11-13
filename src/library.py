from typing import List, Optional
from datetime import datetime, timedelta
from .book import Book
from .borrower import Borrower

class Library:
    def __init__(self):
        self.books: List[Book] = []
        self.borrowers: List[Borrower] = []
        self.default_due_days = 14

    # ------------ Book operations ------------
    def add_book(self, book: Book):
        # if ISBN exists, increment quantity and update other fields
        existing = self.find_book_by_isbn(book.isbn)
        if existing:
            existing.quantity += book.quantity
            existing.title = book.title or existing.title
            existing.author = book.author or existing.author
            existing.genre = book.genre or existing.genre
        else:
            self.books.append(book)

    def update_book(self, isbn: str, title=None, author=None, genre=None, quantity=None) -> bool:
        b = self.find_book_by_isbn(isbn)
        if not b:
            return False
        if title is not None: b.title = title
        if author is not None: b.author = author
        if genre is not None: b.genre = genre
        if quantity is not None:
            if quantity < 0: raise ValueError("Quantity cannot be negative")
            b.quantity = quantity
        return True

    def remove_book(self, isbn: str) -> bool:
        b = self.find_book_by_isbn(isbn)
        if not b: return False
        self.books.remove(b)
        return True

    def find_book_by_isbn(self, isbn: str) -> Optional[Book]:
        for b in self.books:
            if b.isbn == isbn:
                return b
        return None

    def search_books(self, title=None, author=None, genre=None):
        results = self.books
        if title:
            results = [b for b in results if title.lower() in b.title.lower()]
        if author:
            results = [b for b in results if author.lower() in (b.author or '').lower()]
        if genre:
            results = [b for b in results if genre.lower() in (b.genre or '').lower()]
        return results

    def list_books(self):
        return list(self.books)

    # ------------ Borrower operations ------------
    def add_borrower(self, borrower: Borrower):
        if self.find_borrower_by_id(borrower.membership_id):
            raise ValueError('Membership ID already exists')
        self.borrowers.append(borrower)

    def update_borrower(self, membership_id: str, name=None, contact=None) -> bool:
        br = self.find_borrower_by_id(membership_id)
        if not br: return False
        if name is not None: br.name = name
        if contact is not None: br.contact = contact
        return True

    def remove_borrower(self, membership_id: str) -> bool:
        br = self.find_borrower_by_id(membership_id)
        if not br: return False
        self.borrowers.remove(br)
        return True

    def find_borrower_by_id(self, membership_id: str) -> Optional[Borrower]:
        for br in self.borrowers:
            if br.membership_id == membership_id:
                return br
        return None

    def list_borrowers(self):
        return list(self.borrowers)

    # ------------ Borrowing logic ------------
    def borrow_book(self, membership_id: str, isbn: str) -> dict:
        borrower = self.find_borrower_by_id(membership_id)
        if not borrower:
            return {"success": False, "error": "Borrower not found"}
        book = self.find_book_by_isbn(isbn)
        if not book:
            return {"success": False, "error": "Book not found"}
        if book.quantity <= 0:
            return {"success": False, "error": "Book not available"}

        borrow_date = datetime.now()
        due_date = borrow_date + timedelta(days=self.default_due_days)
        borrower.borrow(isbn, borrow_date, due_date)
        book.quantity -= 1
        return {"success": True, "borrow_date": borrow_date, "due_date": due_date}

    def return_book(self, membership_id: str, isbn: str) -> dict:
        borrower = self.find_borrower_by_id(membership_id)
        if not borrower:
            return {"success": False, "error": "Borrower not found"}
        rec = borrower.return_book(isbn)
        if not rec:
            return {"success": False, "error": "This borrower did not borrow this book"}
        # restore book quantity
        book = self.find_book_by_isbn(isbn)
        if book:
            book.quantity += 1
        return {"success": True, "return_date": rec.borrow_date}  # returning borrow_date as info

    def borrower_records(self, membership_id: str):
        borrower = self.find_borrower_by_id(membership_id)
        if not borrower:
            return None
        now = datetime.now()
        records = []
        for rec in borrower.list_borrowed():
            overdue = now > rec.due_date
            records.append({
                "isbn": rec.isbn,
                "borrow_date": rec.borrow_date,
                "due_date": rec.due_date,
                "overdue": overdue
            })
        return records
