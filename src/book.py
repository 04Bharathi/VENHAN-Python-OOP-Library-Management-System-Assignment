from dataclasses import dataclass

@dataclass
class Book:
    title: str
    author: str
    isbn: str
    genre: str
    quantity: int = 1

    def is_available(self):
        return self.quantity > 0

    def update_quantity(self, new_quantity: int):
        if new_quantity < 0:
            raise ValueError("Quantity cannot be negative")
        self.quantity = new_quantity
