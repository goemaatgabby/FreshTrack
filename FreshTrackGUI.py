"""FreshTrack Tkinter interface: Sprint 3 features use custom structures."""
import tkinter as tk
from datetime import date
from tkinter import ttk, messagebox
from GroceryInventory import GroceryInventory

class FreshTrackGUI:
    def __init__(self, root):
        self.root = root
        root.title("FreshTrack - Grocery Expiration Tracker")
        root.geometry("900x630")
        root.minsize(700, 540)
        root.configure(bg="#eaf4e5")
        self.inventory = GroceryInventory()

        tk.Label(root, text="FreshTrack Grocery Tracker", font=("Arial", 20, "bold"),
                 bg="#eaf4e5", fg="#31572c").pack(pady=14)
        form = tk.Frame(root, bg="#eaf4e5")
        form.pack(pady=5)
        self.name_entry = self.make_entry(form, "Grocery Name:", 0)
        self.quantity_entry = self.make_entry(form, "Quantity:", 1)
        self.date_entry = self.make_entry(form, "Expiration Date (YYYY-MM-DD):", 2)

        tk.Button(root, text="Add Grocery", command=self.add_grocery,
                  bg="#4f7048", fg="white", width=22).pack(pady=10)

        area = tk.Frame(root)
        area.pack(padx=15, pady=6, fill="both", expand=True)
        self.table = ttk.Treeview(area, columns=("ID", "Name", "Quantity", "Expiration"),
                                  show="headings", selectmode="browse", height=10)
        for column, width in [("ID", 60), ("Name", 250), ("Quantity", 100), ("Expiration", 180)]:
            self.table.heading(column, text=column)
            self.table.column(column, width=width, anchor="center")
        scrollbar = ttk.Scrollbar(area, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", expand=True, fill="both")
        scrollbar.pack(side="right", fill="y")
        self.table.tag_configure("expired", background="#ffdddd")
        self.table.tag_configure("soon", background="#fff4cc")

        row = tk.Frame(root, bg="#eaf4e5")
        row.pack(pady=7)
        tk.Label(row, text="Search Name:", bg="#eaf4e5").pack(side="left", padx=4)
        self.search_entry = tk.Entry(row, width=23)
        self.search_entry.pack(side="left", padx=4)
        tk.Button(row, text="Search", command=self.search_grocery).pack(side="left", padx=4)
        tk.Button(row, text="Show All", command=self.display_groceries).pack(side="left", padx=4)

        actions = tk.Frame(root, bg="#eaf4e5")
        actions.pack(pady=6)
        tk.Button(actions, text="Sort A-Z", command=self.sort_groceries).pack(side="left", padx=5)
        tk.Button(actions, text="Expiring Within 7 Days", command=self.show_expiring).pack(side="left", padx=5)
        tk.Button(actions, text="Delete Selected", command=self.delete_selected).pack(side="left", padx=5)

        self.status = tk.StringVar(value="Inventory: 0 groceries")
        tk.Label(root, textvariable=self.status, bg="#eaf4e5", fg="#31572c").pack(pady=(0, 12))

    def make_entry(self, parent, label, row):
        tk.Label(parent, text=label, bg="#eaf4e5").grid(row=row, column=0, sticky="e", padx=6, pady=5)
        entry = tk.Entry(parent, width=28)
        entry.grid(row=row, column=1, padx=6, pady=5)
        return entry

    def add_grocery(self):
        try:
            quantity = int(self.quantity_entry.get().strip())
        except ValueError:
            messagebox.showerror("Invalid Input", "Quantity must be a positive whole number.")
            return
        try:
            item = self.inventory.add_grocery(
                self.name_entry.get(), quantity, self.date_entry.get().strip()
            )
        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))
            return
        self.display_groceries()
        for entry in (self.name_entry, self.quantity_entry, self.date_entry):
            entry.delete(0, tk.END)
        self.status.set(f"Added {item.name}. Inventory: {len(self.inventory)} groceries")

    def display_groceries(self, items=None):
        if items is None:
            items = self.inventory.all_groceries()
        for row_id in self.table.get_children():
            self.table.delete(row_id)
        today = date.today()
        for item in items:
            days_left = (item.expiration_date - today).days
            tag = ("expired",) if days_left < 0 else (("soon",) if days_left <= 7 else ())
            self.table.insert("", tk.END, iid=str(item.item_id),
                              values=(item.item_id, item.name, item.quantity, item.expiration_date),
                              tags=tag)
        self.status.set(f"Showing {len(items)} of {len(self.inventory)} groceries")

    def search_grocery(self):
        query = self.search_entry.get().strip()
        if not query:
            messagebox.showerror("Search Error", "Enter a name to search for.")
            return
        results = self.inventory.search_by_name(query)
        self.display_groceries(results)
        if not results:
            messagebox.showinfo("Search Results", "No matching groceries found.")

    def sort_groceries(self):
        self.display_groceries(self.inventory.alphabetical_groceries())
        self.status.set("Sorted A-Z using insertion sort")

    def show_expiring(self):
        items = self.inventory.expiring_soon(7)
        self.display_groceries(items)
        self.status.set(f"{len(items)} items expired or expiring within 7 days")
        if not items:
            messagebox.showinfo("Expirations", "No groceries are expiring within 7 days.")

    def delete_selected(self):
        selected = self.table.selection()
        if not selected:
            messagebox.showwarning("Select a Grocery", "Select a grocery row first.")
            return
        item_id = int(selected[0])
        item = self.inventory.get_grocery(item_id)
        if item is None:
            self.display_groceries()
            return
        if messagebox.askyesno("Delete Grocery", f"Delete {item.name}?"):
            self.inventory.remove_grocery(item_id)
            self.display_groceries()
            self.status.set(f"Deleted {item.name}. Inventory: {len(self.inventory)} groceries")
