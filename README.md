# FreshTrack — Grocery Expiration Tracker

A Python Data Structures final project that helps users organize groceries and identify foods expiring soon.

## Sprint 3 — What's new

- **Custom hash table** in `GroceryHashTable.py`: stores grocery items by unique ID using separate chaining; resizes as the inventory grows.
- **Custom binary min-heap** in `ExpirationMinHeap.py`: keeps the earliest expiration date at the top and powers the expiration filter.
- **Insertion sort written from scratch** in `SortingAlgorithms.py`: alphabetizes grocery names using no built-in sorting algorithm.
- **Inventory coordinator** in `GroceryInventory.py`: updates the hash table and heap together when adding or removing groceries.
- **Updated Tkinter GUI** in `FreshTrackGUI.py`: adds `Sort A-Z`, `Expiring Within 7 Days`, and `Delete Selected` buttons alongside the existing add, search, and show-all actions.
- **Unit tests** in `test_freshtrack.py`: checks input validation, collision handling, sorting, heap ordering, and inventory integration.

## Files

| File | Description | Sprint 3 action |
|---|---|---|
| `GroceryItem.py` | Grocery item class with date and input validation | Updated from Sprint 1 |
| `GroceryHashTable.py` | Custom hash table | New |
| `ExpirationMinHeap.py` | Custom min-heap | New |
| `SortingAlgorithms.py` | Manual insertion sort | New |
| `GroceryInventory.py` | Connects structures to UI | New |
| `FreshTrackGUI.py` | User interface | Updated from Sprint 2 |
| `main.py` | Launches GUI | Same role as Sprint 2 |
| `test_freshtrack.py` | Automated unit tests | New |

## Requirements

Python 3.9 or newer, with Tkinter (normally bundled on Windows). No third-party packages required.

## Run in Visual Studio Code

Open this folder in VS Code and use a terminal:

```bash
python main.py
```

Or on Windows, if needed: `py main.py`.

Run the automated tests:

```bash
python -m unittest -v test_freshtrack.py
```

## Manual GUI tests

1. Add `Milk` with quantity `1` and expiration `2026-12-04`.
2. Add `Bread` with quantity `2` and expiration `2026-12-06`.
3. Add `Apples` with quantity `5` and expiration `2026-12-20`.
4. Click `Sort A-Z`. The names should appear Apples, Bread, Milk.
5. Click `Expiring Within 7 Days`. Results depend on today's date; already-expired items are also included.
6. Search for `milk`. The matching grocery should display.
7. Enter invalid values (blank name, quantity 0, date `2026-02-30`) and verify error messages.
8. Select a grocery, click `Delete Selected`, then check that it is gone from search and expiration results.

## Current limitations and Sprint 4

- Inventory is stored **in memory**; closing the program clears the items. File save/load would be a possible future feature.
- The hash table provides average-case efficient lookup **by ID**; partial name search scans entries.
- Removing an arbitrary ID from the min-heap scans for that ID before restoring heap order.
- Sprint 4 can add persistence, polish the interface, expand tests, and prepare the final video/report.

## GitHub commit

Suggested commit message: `Sprint 3: Add hash table, min-heap, insertion sort and expiration tracking`
