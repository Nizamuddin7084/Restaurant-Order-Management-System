
import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection


BG = "#F1F5F9"
NAVY = "#172554"
BLUE = "#2563EB"
GREEN = "#16A34A"
RED = "#DC2626"
WHITE = "#FFFFFF"


class OrderManagement:

    def __init__(self, parent):

        self.parent = parent
        self.cart = []
        self.customer_map = {}
        self.food_map = {}

        self.frame = tk.Frame(parent, bg=BG)
        self.frame.pack(fill="both", expand=True)

        self.create_gui()
        self.load_customers()
        self.load_food_items()
        self.load_orders()

    def create_gui(self):

        tk.Label(
            self.frame,
            text="Order Management",
            font=("Arial", 23, "bold"),
            bg=BG,
            fg=NAVY
        ).pack(anchor="w", pady=(0, 15))

        # Order selection form
        form = tk.LabelFrame(
            self.frame,
            text="Create New Order",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=NAVY,
            padx=15,
            pady=12
        )
        form.pack(fill="x")

        self.customer_var = tk.StringVar()
        self.food_var = tk.StringVar()
        self.quantity_var = tk.StringVar(value="1")

        tk.Label(
            form, text="Select Customer",
            bg=WHITE, font=("Arial", 10, "bold")
        ).grid(row=0, column=0, sticky="w", padx=10)

        self.customer_box = ttk.Combobox(
            form,
            textvariable=self.customer_var,
            state="readonly",
            width=27
        )
        self.customer_box.grid(
            row=1, column=0, padx=10, pady=8
        )

        tk.Label(
            form, text="Select Food Item",
            bg=WHITE, font=("Arial", 10, "bold")
        ).grid(row=0, column=1, sticky="w", padx=10)

        self.food_box = ttk.Combobox(
            form,
            textvariable=self.food_var,
            state="readonly",
            width=27
        )
        self.food_box.grid(
            row=1, column=1, padx=10, pady=8
        )

        tk.Label(
            form, text="Quantity",
            bg=WHITE, font=("Arial", 10, "bold")
        ).grid(row=0, column=2, sticky="w", padx=10)

        ttk.Spinbox(
            form,
            from_=1,
            to=100,
            textvariable=self.quantity_var,
            width=10
        ).grid(row=1, column=2, padx=10, pady=8)

        tk.Button(
            form,
            text="Add Item",
            bg=GREEN,
            fg=WHITE,
            font=("Arial", 10, "bold"),
            relief="flat",
            padx=18,
            pady=8,
            command=self.add_item
        ).grid(row=1, column=3, padx=15)

        # Cart section
        cart_frame = tk.LabelFrame(
            self.frame,
            text="Current Order Items",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=NAVY,
            padx=10,
            pady=10
        )
        cart_frame.pack(fill="both", expand=True, pady=12)

        columns = (
            "Food ID", "Food Name",
            "Price", "Quantity", "Subtotal"
        )

        self.cart_table = ttk.Treeview(
            cart_frame,
            columns=columns,
            show="headings",
            height=5
        )

        for col in columns:
            self.cart_table.heading(col, text=col)
            self.cart_table.column(
                col, anchor="center", width=125
            )

        self.cart_table.pack(
            fill="both", expand=True
        )

        # Cart buttons and total
        bottom = tk.Frame(cart_frame, bg=WHITE)
        bottom.pack(fill="x", pady=10)

        tk.Button(
            bottom,
            text="Remove Selected",
            bg=RED,
            fg=WHITE,
            relief="flat",
            padx=12,
            pady=7,
            command=self.remove_item
        ).pack(side="left", padx=5)

        tk.Button(
            bottom,
            text="Clear Order",
            bg="#64748B",
            fg=WHITE,
            relief="flat",
            padx=12,
            pady=7,
            command=self.clear_cart
        ).pack(side="left", padx=5)

        self.total_label = tk.Label(
            bottom,
            text="Total: Rs. 0.00",
            font=("Arial", 16, "bold"),
            bg=WHITE,
            fg=GREEN
        )
        self.total_label.pack(side="right", padx=15)

        tk.Button(
            cart_frame,
            text="PLACE ORDER",
            bg=BLUE,
            fg=WHITE,
            font=("Arial", 12, "bold"),
            relief="flat",
            padx=25,
            pady=10,
            command=self.place_order
        ).pack(pady=8)

        # Order history
        history = tk.LabelFrame(
            self.frame,
            text="Recent Order History",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=NAVY,
            padx=10,
            pady=8
        )
        history.pack(fill="both", expand=True)

        order_columns = (
            "Order ID", "Customer",
            "Date", "Total Amount", "Status"
        )

        self.order_table = ttk.Treeview(
            history,
            columns=order_columns,
            show="headings",
            height=5
        )

        for col in order_columns:
            self.order_table.heading(col, text=col)
            self.order_table.column(
                col, anchor="center", width=140
            )

        self.order_table.pack(
            fill="both", expand=True
        )

    # Load registered customers
    def load_customers(self):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT customer_id, name, phone FROM customers"
        )

        rows = cursor.fetchall()
        conn.close()

        self.customer_map = {}

        values = []

        for customer_id, name, phone in rows:

            label = f"{customer_id} - {name} ({phone})"

            self.customer_map[label] = customer_id
            values.append(label)

        self.customer_box["values"] = values

    # Load available food items
    def load_food_items(self):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT food_id, food_name, price FROM food_menu"
        )

        rows = cursor.fetchall()
        conn.close()

        self.food_map = {}

        values = []

        for food_id, name, price in rows:

            label = f"{food_id} - {name} - Rs.{price:.2f}"

            self.food_map[label] = (
                food_id, name, float(price)
            )

            values.append(label)

        self.food_box["values"] = values

    # Add item to cart
    def add_item(self):

        food_label = self.food_var.get()

        if food_label not in self.food_map:
            messagebox.showwarning(
                "Warning", "Please select a food item"
            )
            return

        try:
            quantity = int(self.quantity_var.get())

            if quantity <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Error", "Enter a valid positive quantity"
            )
            return

        food_id, name, price = self.food_map[food_label]

        subtotal = price * quantity

        # Add a separate cart row for each selection
        self.cart.append({
            "food_id": food_id,
            "name": name,
            "price": price,
            "quantity": quantity,
            "subtotal": subtotal
        })

        self.refresh_cart()

        self.quantity_var.set("1")

    # Refresh cart table and total
    def refresh_cart(self):

        for row in self.cart_table.get_children():
            self.cart_table.delete(row)

        total = 0

        for index, item in enumerate(self.cart):

            self.cart_table.insert(
                "",
                "end",
                iid=str(index),
                values=(
                    item["food_id"],
                    item["name"],
                    f'{item["price"]:.2f}',
                    item["quantity"],
                    f'{item["subtotal"]:.2f}'
                )
            )

            total += item["subtotal"]

        self.total_label.config(
            text=f"Total: Rs. {total:.2f}"
        )

    # Remove selected item
    def remove_item(self):

        selected = self.cart_table.selection()

        if not selected:
            messagebox.showwarning(
                "Warning", "Select an item to remove"
            )
            return

        index = int(selected[0])

        self.cart.pop(index)

        self.refresh_cart()

    # Clear current cart
    def clear_cart(self):

        self.cart = []
        self.refresh_cart()

        self.customer_var.set("")
        self.food_var.set("")
        self.quantity_var.set("1")

    # Save order to SQLite
    def place_order(self):

        customer_label = self.customer_var.get()

        if customer_label not in self.customer_map:
            messagebox.showwarning(
                "Warning", "Please select a customer"
            )
            return

        if not self.cart:
            messagebox.showwarning(
                "Warning", "Please add food items first"
            )
            return

        customer_id = self.customer_map[customer_label]

        total = sum(
            item["subtotal"] for item in self.cart
        )

        conn = get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute(
                """INSERT INTO orders
                   (customer_id, total_amount, status)
                   VALUES (?, ?, ?)""",
                (customer_id, total, "Pending")
            )

            order_id = cursor.lastrowid

            for item in self.cart:

                cursor.execute(
                    """INSERT INTO order_items
                       (order_id, food_id, quantity, subtotal)
                       VALUES (?, ?, ?, ?)""",
                    (
                        order_id,
                        item["food_id"],
                        item["quantity"],
                        item["subtotal"]
                    )
                )

            conn.commit()

        except Exception as error:

            conn.rollback()

            messagebox.showerror(
                "Database Error", str(error)
            )

            conn.close()
            return

        conn.close()

        messagebox.showinfo(
            "Order Successful",
            f"Order ID: {order_id}\n"
            f"Total Amount: Rs. {total:.2f}\n"
            "Order saved successfully!"
        )

        self.clear_cart()
        self.load_orders()

    # Display saved orders
    def load_orders(self):

        for row in self.order_table.get_children():
            self.order_table.delete(row)

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                o.order_id,
                c.name,
                o.order_date,
                o.total_amount,
                o.status
            FROM orders o
            JOIN customers c
                ON o.customer_id = c.customer_id
            ORDER BY o.order_id DESC
        """)

        rows = cursor.fetchall()
        conn.close()

        for row in rows:

            self.order_table.insert(
                "",
                "end",
                values=(
                    row[0],
                    row[1],
                    row[2],
                    f"Rs. {row[3]:.2f}",
                    row[4]
                )
            )
