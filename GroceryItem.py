"""One grocery item with validated name, quantity, and expiration date."""
from datetime import datetime
from re import fullmatch

class GroceryItem:
    def __init__(self, item_id, name, quantity, expiration_date):
        if not isinstance(item_id, int) or isinstance(item_id, bool) or item_id < 1:
            raise ValueError("Item ID must be a positive whole number.")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Grocery name cannot be empty.")
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Quantity must be a positive whole number.")
        if not isinstance(expiration_date, str) or not fullmatch(r"\d{4}-\d{2}-\d{2}", expiration_date):
            raise ValueError("Expiration date must use YYYY-MM-DD format.")
        try:
            parsed = datetime.strptime(expiration_date, "%Y-%m-%d").date()
        except ValueError as exc:
            raise ValueError("Expiration date must be a valid calendar date.") from exc
        self.item_id = item_id
        self.name = name.strip()
        self.quantity = quantity
        self.expiration_date = parsed

    def __str__(self):
        return (f"ID: {self.item_id}, Name: {self.name}, "
                f"Quantity: {self.quantity}, Expires: {self.expiration_date}")
