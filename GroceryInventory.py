"""Coordinates the custom hash table, min-heap, and insertion sort."""
from datetime import date, timedelta
from GroceryItem import GroceryItem
from GroceryHashTable import GroceryHashTable
from ExpirationMinHeap import ExpirationMinHeap
from SortingAlgorithms import insertion_sort_by_name

class GroceryInventory:
    def __init__(self):
        self.table = GroceryHashTable()
        self.expiration_heap = ExpirationMinHeap()
        self.next_id = 1

    def add_grocery(self, name, quantity, expiration_date):
        item = GroceryItem(self.next_id, name, quantity, expiration_date)
        self.table.insert(item)
        self.expiration_heap.push(item)
        self.next_id += 1
        return item

    def get_grocery(self, item_id):
        return self.table.get(item_id)

    def remove_grocery(self, item_id):
        if self.table.get(item_id) is None:
            return False
        self.expiration_heap.remove(item_id)
        self.table.remove(item_id)
        return True

    def all_groceries(self):
        return list(self.table.values())

    def search_by_name(self, text):
        """Case-insensitive substring search (scans names, unlike ID lookup)."""
        query = text.strip().casefold()
        if not query:
            return []
        return [item for item in self.table.values() if query in item.name.casefold()]

    def alphabetical_groceries(self):
        return insertion_sort_by_name(self.table.values())

    def expiring_soon(self, days=7, today=None):
        """Include expired items plus those expiring within `days` days."""
        if not isinstance(days, int) or days < 0:
            raise ValueError("Days must be a nonnegative integer.")
        today = date.today() if today is None else today
        return self.expiration_heap.items_expiring_by(today + timedelta(days=days))

    def __len__(self):
        return len(self.table)
