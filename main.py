from src.library import Library
from src.book import Book
from src.borrower import Borrower
from datetime import datetime

def print_book(b):
    print(f"ISBN: {b.isbn} | Title: {b.title} | Author: {b.author} | Genre: {b.genre} | Qty: {b.quantity}")

def print_borrower(br):
    print(f"ID: {br.membership_id} | Name: {br.name} | Contact: {br.contact} | Borrowed: {len(br.borrowed_books)}")

def main():
    lib = Library()

    # sample data to help testing quickly
    lib.add_book(Book('The Odyssey', 'Homer', '9780140449136', 'Epic', 5))
    lib.add_book(Book('The Hobbit', 'J.R.R. Tolkien', '9780261103573', 'Fantasy', 3))
    lib.add_borrower(Borrower('Alice', 'alice@example.com', 'M001'))
    lib.add_borrower(Borrower('Bob', 'bob@example.com', 'M002'))

    menu = '''\nLibrary Menu:
    1. List books
    2. Add book
    3. Update book
    4. Remove book
    5. Search books
    6. List borrowers
    7. Add borrower
    8. Update borrower
    9. Remove borrower
    10. Borrow book
    11. Return book
    12. View borrower records
    13. Exit
    '''

    while True:
        print(menu)
        choice = input("Enter choice: ").strip()
        try:
            if choice == '1':
                books = lib.list_books()
                if not books:
                    print("No books available.")
                for b in books:
                    print_book(b)

            elif choice == '2':
                isbn = input("ISBN: ").strip()
                title = input("Title: ").strip()
                author = input("Author: ").strip()
                genre = input("Genre: ").strip()
                qty = int(input("Quantity: ").strip())
                lib.add_book(Book(title, author, isbn, genre, qty))
                print("Book added.")

            elif choice == '3':
                isbn = input("ISBN to update: ").strip()
                title = input("New Title (leave blank to skip): ").strip() or None
                author = input("New Author (leave blank to skip): ").strip() or None
                genre = input("New Genre (leave blank to skip): ").strip() or None
                qty_raw = input("New Quantity (leave blank to skip): ").strip()
                qty = int(qty_raw) if qty_raw else None
                ok = lib.update_book(isbn, title=title, author=author, genre=genre, quantity=qty)
                print("Updated." if ok else "Book not found.")

            elif choice == '4':
                isbn = input("ISBN to remove: ").strip()
                ok = lib.remove_book(isbn)
                print("Removed." if ok else "Book not found.")

            elif choice == '5':
                title = input("Title contains (leave blank to skip): ").strip() or None
                author = input("Author contains (leave blank to skip): ").strip() or None
                genre = input("Genre contains (leave blank to skip): ").strip() or None
                results = lib.search_books(title=title, author=author, genre=genre)
                if not results:
                    print("No books found.")
                for b in results:
                    print_book(b)

            elif choice == '6':
                brs = lib.list_borrowers()
                if not brs:
                    print("No borrowers.")
                for br in brs:
                    print_borrower(br)

            elif choice == '7':
                mid = input("Membership ID: ").strip()
                name = input("Name: ").strip()
                contact = input("Contact: ").strip()
                try:
                    lib.add_borrower(Borrower(name, contact, mid))
                    print("Borrower added.")
                except ValueError as e:
                    print("Error:", e)

            elif choice == '8':
                mid = input("Membership ID to update: ").strip()
                name = input("New name (leave blank to skip): ").strip() or None
                contact = input("New contact (leave blank to skip): ").strip() or None
                ok = lib.update_borrower(mid, name=name, contact=contact)
                print("Updated." if ok else "Borrower not found.")

            elif choice == '9':
                mid = input("Membership ID to remove: ").strip()
                ok = lib.remove_borrower(mid)
                print("Removed." if ok else "Borrower not found.")

            elif choice == '10':
                mid = input("Membership ID: ").strip()
                isbn = input("ISBN: ").strip()
                res = lib.borrow_book(mid, isbn)
                if res.get('success'):
                    print("Borrowed successfully. Due date:", res.get('due_date'))
                else:
                    print("Error:", res.get('error'))

            elif choice == '11':
                mid = input("Membership ID: ").strip()
                isbn = input("ISBN to return: ").strip()
                res = lib.return_book(mid, isbn)
                if res.get('success'):
                    print("Returned successfully.")
                else:
                    print("Error:", res.get('error'))

            elif choice == '12':
                mid = input("Membership ID: ").strip()
                records = lib.borrower_records(mid)
                if records is None:
                    print("Borrower not found.")
                elif not records:
                    print("No borrow records.")
                else:
                    for r in records:
                        overdue = 'YES' if r['overdue'] else 'NO'
                        print(f"ISBN: {r['isbn']} | Borrowed: {r['borrow_date']} | Due: {r['due_date']} | Overdue: {overdue}")

            elif choice == '13':
                print('Goodbye!')
                break
            else:
                print('Invalid choice.')
        except Exception as e:
            print('Error:', e)

if __name__ == '__main__':
    main()
