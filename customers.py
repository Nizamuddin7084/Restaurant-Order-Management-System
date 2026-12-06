
import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection


BG = "#F1F5F9"
NAVY = "#172554"
BLUE = "#2563EB"
GREEN = "#16A34A"
RED = "#DC2626"
WHITE = "#FFFFFF"


class CustomerManagement:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg=BG)
        self.frame.pack(fill="both", expand=True)

        self.create_gui()
        self.load_customers()

    def create_gui(self):

        tk.Label(
            self.frame,
            text="Customer Management",
            font=("Arial", 23, "bold"),
            bg=BG,
            fg=NAVY
        ).pack(anchor="w", pady=(0, 20))

        # Customer Form
        form = tk.LabelFrame(
            self.frame,
            text="Customer Details",
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=NAVY,
            padx=20,
            pady=15
        )
        form.pack(fill="x", pady=5)

        self.customer_id = tk.StringVar()
        self.name = tk.StringVar()
        self.phone = tk.StringVar()
        self.search = tk.StringVar()

        fields = [
            ("Customer ID", self.customer_id),
            ("Customer Name", self.name),
            ("Phone Number", self.phone)
        ]

        for col, (label, variable) in enumerate(fields):

            tk.Label(
                form,
                text=label,
                font=("Arial", 10, "bold"),
                bg=WHITE
            ).grid(
                row=0, column=col,
                padx=15, pady=8, sticky="w"
            )

            ttk.Entry(
                form,
                textvariable=variable,
                width=25,
                state="readonly" if col == 0 else "normal"
            ).grid(
                row=1, column=col,
                padx=15, pady=8
            )

        # Buttons
        button_frame = tk.Frame(form, bg=WHITE)
        button_frame.grid(
            row=2, column=0,
            columnspan=3, pady=15
        )

        self.make_button(
            button_frame, "Add Customer",
            GREEN, self.add_customer
        )

        self.make_button(
            button_frame, "Update",
            BLUE, self.update_customer
        )

        self.make_button(
            button_frame, "Delete",
            RED, self.delete_customer
        )

        self.make_button(
            button_frame, "Clear",
            "#64748B", self.clear_fields
        )

        # Search section
        search_frame = tk.Frame(self.frame, bg=BG)
        search_frame.pack(fill="x", pady=15)

        tk.Label(
            search_frame,
            text="Search Customer:",
            font=("Arial", 11, "bold"),
            bg=BG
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
            command=self.search_customer
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            bg=NAVY,
            fg=WHITE,
            relief="flat",
            padx=15,
            command=self.load_customers
        ).pack(side="left", padx=5)

        # Customer Table
        table_frame = tk.Frame(self.frame, bg=WHITE)
        table_frame.pack(fill="both", expand=True)

        columns = ("ID", "Customer Name", "Phone Number")

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=12
        )

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(
                col, anchor="center", width=200
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        self.table.pack(
            side="left", fill="both", expand=True
        )

        scrollbar.pack(side="right", fill="y")

        self.table.bind(
            "<<TreeviewSelect>>", self.select_customer
        )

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

    def load_customers(self):

        for row in self.table.get_children():
            self.table.delete(row)

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM customers ORDER BY customer_id"
        )

        for row in cursor.fetchall():
            self.table.insert("", "end", values=row)

        conn.close()

    def add_customer(self):

        name = self.name.get().strip()
        phone = self.phone.get().strip()

        if not name or not phone:
            messagebox.showwarning(
                "Warning", "Please fill all fields"
            )
            return

        if not name.replace(" ", "").isalpha():
            messagebox.showerror(
                "Error", "Enter a valid customer name"
            )
            return

        if not phone.isdigit() or len(phone) != 10:
            messagebox.showerror(
                "Error", "Enter a valid 10-digit phone number"
            )
            return

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """INSERT INTO customers (name, phone)
               VALUES (?, ?)""",
            (name, phone)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Success", "Customer added successfully!"
        )

        self.clear_fields()
        self.load_customers()

    def select_customer(self, event):

        selected = self.table.focus()

        if selected:

            values = self.table.item(
                selected, "values"
            )

            self.customer_id.set(values[0])
            self.name.set(values[1])
            self.phone.set(values[2])

    def update_customer(self):

        if not self.customer_id.get():
            messagebox.showwarning(
                "Warning", "Select a customer first"
            )
            return

        name = self.name.get().strip()
        phone = self.phone.get().strip()

        if not name or not name.replace(" ", "").isalpha():
            messagebox.showerror(
                "Error", "Enter a valid customer name"
            )
            return

        if not phone.isdigit() or len(phone) != 10:
            messagebox.showerror(
                "Error", "Enter a valid 10-digit phone number"
            )
            return

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """UPDATE customers
               SET name=?, phone=?
               WHERE customer_id=?""",
            (name, phone, self.customer_id.get())
        )

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Success", "Customer updated successfully!"
        )

        self.clear_fields()
        self.load_customers()

    def delete_customer(self):

        if not self.customer_id.get():
            messagebox.showwarning(
                "Warning", "Select a customer first"
            )
            return

        if not messagebox.askyesno(
            "Confirm", "Delete this customer?"
        ):
            return

        conn = get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute(
                """DELETE FROM customers
                   WHERE customer_id=?""",
                (self.customer_id.get(),)
            )

            conn.commit()

        except Exception:
            conn.close()

            messagebox.showerror(
                "Delete Error",
                "Customer cannot be deleted because orders "
                "are associated with this customer."
            )
            return

        conn.close()

        messagebox.showinfo(
            "Success", "Customer deleted successfully!"
        )

        self.clear_fields()
        self.load_customers()

    def search_customer(self):

        keyword = self.search.get().strip()

        for row in self.table.get_children():
            self.table.delete(row)

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """SELECT * FROM customers
               WHERE name LIKE ? OR phone LIKE ?""",
            (f"%{keyword}%", f"%{keyword}%")
        )

        for row in cursor.fetchall():
            self.table.insert("", "end", values=row)

        conn.close()

    def clear_fields(self):

        self.customer_id.set("")
        self.name.set("")
        self.phone.set("")
