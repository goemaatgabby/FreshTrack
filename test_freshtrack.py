"""Unit tests for FreshTrack Sprint 3. Run: python -m unittest -v"""
import unittest
from datetime import date
from GroceryItem import GroceryItem
from GroceryHashTable import GroceryHashTable
from ExpirationMinHeap import ExpirationMinHeap
from GroceryInventory import GroceryInventory
from SortingAlgorithms import insertion_sort_by_name

class TestGroceryItem(unittest.TestCase):
    def test_valid_item(self):
        item = GroceryItem(1, "Milk", 2, "2026-12-15")
        self.assertEqual(item.expiration_date, date(2026, 12, 15))

    def test_invalid_inputs(self):
        for name, count, when in [
            ("", 1, "2026-12-15"), ("Bread", 0, "2026-12-15"),
            ("Bread", -2, "2026-12-15"), ("Bread", 2, "2026-02-30"),
            ("Bread", 2, "2026-2-3")
        ]:
            with self.subTest(name=name, count=count, when=when):
                with self.assertRaises(ValueError):
                    GroceryItem(1, name, count, when)

class TestHashTable(unittest.TestCase):
    def test_collision_and_removal(self):
        table = GroceryHashTable(capacity=3)
        milk = GroceryItem(1, "Milk", 1, "2026-12-05")
        eggs = GroceryItem(4, "Eggs", 12, "2026-12-15")
        table.insert(milk)
        table.insert(eggs)
        self.assertIs(table.get(1), milk)
        self.assertIs(table.get(4), eggs)
        self.assertTrue(table.remove(1))
        self.assertIsNone(table.get(1))
        self.assertFalse(table.remove(99))

    def test_duplicates(self):
        table = GroceryHashTable()
        table.insert(GroceryItem(1, "Milk", 1, "2026-12-05"))
        with self.assertRaises(ValueError):
            table.insert(GroceryItem(1, "Bread", 1, "2026-12-05"))

class TestMinHeap(unittest.TestCase):
    def test_earliest_first(self):
        heap = ExpirationMinHeap()
        for item in [
            GroceryItem(1, "Bread", 1, "2026-12-21"),
            GroceryItem(2, "Milk", 1, "2026-12-04"),
            GroceryItem(3, "Eggs", 1, "2026-12-09")
        ]:
            heap.push(item)
        self.assertEqual(heap.peek().name, "Milk")
        self.assertEqual([heap.pop().name for _ in range(3)], ["Milk", "Eggs", "Bread"])
        self.assertIsNone(heap.pop())

    def test_expiring_query_does_not_delete(self):
        heap = ExpirationMinHeap()
        heap.push(GroceryItem(1, "Milk", 1, "2026-12-04"))
        heap.push(GroceryItem(2, "Eggs", 1, "2026-12-15"))
        self.assertEqual([x.name for x in heap.items_expiring_by(date(2026, 12, 8))], ["Milk"])
        self.assertEqual(len(heap), 2)
        self.assertTrue(heap.remove(1))
        self.assertEqual(heap.peek().name, "Eggs")

class TestSorting(unittest.TestCase):
    def test_insertion_sort(self):
        original = [
            GroceryItem(1, "Zucchini", 1, "2026-12-10"),
            GroceryItem(2, "apples", 1, "2026-12-10"),
            GroceryItem(3, "Bread", 1, "2026-12-10")
        ]
        self.assertEqual([x.name for x in insertion_sort_by_name(original)],
                         ["apples", "Bread", "Zucchini"])
        self.assertEqual(original[0].name, "Zucchini")

class TestInventory(unittest.TestCase):
    def test_add_find_sort_expire_remove(self):
        inventory = GroceryInventory()
        milk = inventory.add_grocery("Milk", 1, "2026-12-04")
        inventory.add_grocery("apples", 4, "2026-12-15")
        inventory.add_grocery("Bread", 2, "2026-12-06")
        self.assertEqual(len(inventory), 3)
        self.assertEqual(inventory.get_grocery(milk.item_id).name, "Milk")
        self.assertEqual([x.name for x in inventory.search_by_name("MIL")], ["Milk"])
        self.assertEqual([x.name for x in inventory.alphabetical_groceries()],
                         ["apples", "Bread", "Milk"])
        self.assertEqual([x.name for x in inventory.expiring_soon(7, date(2026, 12, 1))],
                         ["Milk", "Bread"])
        self.assertTrue(inventory.remove_grocery(milk.item_id))
        self.assertIsNone(inventory.get_grocery(milk.item_id))
        self.assertEqual([x.name for x in inventory.expiring_soon(7, date(2026, 12, 1))],
                         ["Bread"])
        self.assertEqual(len(inventory), 2)

if __name__ == "__main__":
    unittest.main()
