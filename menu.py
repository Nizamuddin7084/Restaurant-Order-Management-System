
import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection


BG = "#F1F5F9"
NAVY = "#172554"
BLUE = "#2563EB"
GREEN = "#16A34A"
RED = "#DC2626"
WHITE = "#FFFFFF"


class FoodMenu:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg=BG)
        self.frame.pack(fill="both", expand=True)

        self.create_gui()
        self.load_food()

    def create_gui(self):

        tk.Label(
            self.frame,
            text="Food Menu Management",
            font=("Arial", 23, "bold"),
            bg=BG,
            fg=NAVY
        ).pack(anchor="w", pady=(0, 20))

        # Form Frame
        form = tk.LabelFrame(
            self.frame,
            text="Food Item Details",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=NAVY,
            padx=15,
            pady=15
        )
        form.pack(fill="x", pady=5)

        self.food_id = tk.StringVar()
        self.food_name = tk.StringVar()
        self.category = tk.StringVar()
        self.price = tk.StringVar()
        self.search = tk.StringVar()

        fields = [
            ("Food ID", self.food_id, 0, True),
            ("Food Name", self.food_name, 1, False),
            ("Category", self.category, 2, False),
            ("Price (Rs.)", self.price, 3, False)
        ]

        for label, variable, col, readonly in fields:

            tk.Label(
                form,
                text=label,
                bg=WHITE,
                font=("Arial", 10, "bold")
            ).grid(row=0, column=col, padx=10, pady=5, sticky="w")

            if col == 2:
                widget = ttk.Combobox(
                    form,
                    textvariable=variable,
                    values=["Fast Food", "Snacks",
                            "Beverages", "Indian", "Italian"],
                    state="readonly",
                    width=17
                )
            else:
                widget = ttk.Entry(
                    form,
                    textvariable=variable,
                    width=20,
                    state="readonly" if readonly else "normal"
                )

            widget.grid(row=1, column=col, padx=10, pady=8)

        # Buttons
        buttons = tk.Frame(form, bg=WHITE)
        buttons.grid(row=2, column=0, columnspan=4, pady=15)

        self.make_button(buttons, "Add Food", GREEN,
                         self.add_food)
        self.make_button(buttons, "Update", BLUE,
                         self.update_food)
        self.make_button(buttons, "Delete", RED,
                         self.delete_food)
        self.make_button(buttons, "Clear", "#64748B",
                         self.clear_fields)

        # Search Frame
        search_frame = tk.Frame(self.frame, bg=BG)
        search_frame.pack(fill="x", pady=15)

        tk.Label(
            search_frame,
            text="Search Food:",
            bg=BG,
            font=("Arial", 11, "bold")
        ).pack(side="left", padx=5)

        ttk.Entry(
            search_frame,
            textvariable=self.search,
            width=30
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Search",
            bg=BLUE,
            fg=WHITE,
            relief="flat",
            padx=15,
            command=self.search_food
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            bg=NAVY,
            fg=WHITE,
            relief="flat",
            padx=15,
            command=self.load_food
        ).pack(side="left", padx=5)

        # Food Table
        table_frame = tk.Frame(self.frame, bg=WHITE)
        table_frame.pack(fill="both", expand=True)

        columns = ("ID", "Food Name", "Category", "Price")

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=12
        )

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, anchor="center", width=150)

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(yscrollcommand=scrollbar.set)

        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.table.bind("<<TreeviewSelect>>", self.select_food)

    def make_button(self, parent, text, color, command):

        tk.Button(
            parent,
            text=text,
            bg=color,
            fg=WHITE,
            font=("Arial", 10, "bold"),
            relief="flat",
            padx=18,
            pady=8,
            command=command,
            cursor="hand2"
        ).pack(side="left", padx=8)

    def load_food(self):

        for row in self.table.get_children():
            self.table.delete(row)

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM food_menu ORDER BY food_id"
        )

        for row in cursor.fetchall():
            self.table.insert("", "end", values=row)

        conn.close()

    def add_food(self):

        name = self.food_name.get().strip()
        category = self.category.get()
        price = self.price.get().strip()

        if not name or not category or not price:
            messagebox.showwarning(
                "Warning", "Please fill all fields"
            )
            return

        try:
            price = float(price)
            if price < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Error", "Enter a valid non-negative price"
            )
            return

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """INSERT INTO food_menu
               (food_name, category, price)
               VALUES (?, ?, ?)""",
            (name, category, price)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Success", "Food item added successfully!"
        )

        self.clear_fields()
        self.load_food()

    def select_food(self, event):

        selected = self.table.focus()

        if selected:
            values = self.table.item(
                selected, "values"
            )

            self.food_id.set(values[0])
            self.food_name.set(values[1])
            self.category.set(values[2])
            self.price.set(values[3])

    def update_food(self):

        if not self.food_id.get():
            messagebox.showwarning(
                "Warning", "Select a food item first"
            )
            return

        try:
            price = float(self.price.get())
            if price < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Error", "Enter a valid non-negative price"
            )
            return

        if not self.food_name.get().strip() or not self.category.get():
            messagebox.showwarning(
                "Warning", "Please fill all fields"
            )
            return

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """UPDATE food_menu
               SET food_name=?, category=?, price=?
               WHERE food_id=?""",
            (
                self.food_name.get().strip(),
                self.category.get(),
                price,
                self.food_id.get()
            )
        )

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Success", "Food item updated!"
        )

        self.clear_fields()
        self.load_food()

    def delete_food(self):

        if not self.food_id.get():
            messagebox.showwarning(
                "Warning", "Select a food item first"
            )
            return

        if not messagebox.askyesno(
            "Confirm", "Delete this food item?"
        ):
            return

        conn = get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute(
                "DELETE FROM food_menu WHERE food_id=?",
                (self.food_id.get(),)
            )
            conn.commit()

        except Exception as error:
            messagebox.showerror(
                "Delete Error",
                "This food item is already used in an order."
            )
            conn.close()
            return

        conn.close()

        messagebox.showinfo(
            "Success", "Food item deleted!"
        )

        self.clear_fields()
        self.load_food()

    def search_food(self):

        keyword = self.search.get().strip()

        for row in self.table.get_children():
            self.table.delete(row)

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """SELECT * FROM food_menu
               WHERE food_name LIKE ?
               OR category LIKE ?""",
            (f"%{keyword}%", f"%{keyword}%")
        )

        for row in cursor.fetchall():
            self.table.insert("", "end", values=row)

        conn.close()

    def clear_fields(self):

        self.food_id.set("")
        self.food_name.set("")
        self.category.set("")
        self.price.set("")
