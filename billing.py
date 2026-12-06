
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from database import get_connection


class BillingManagement:

    def __init__(self, parent):
        self.parent = parent
        self.create_gui()

    def create_gui(self):
        tk.Label(
            self.parent,
            text="Billing Management",
            font=("Arial", 24, "bold"),
            bg="#F1F5F9",
            fg="#1E293B"
        ).pack(anchor="w", pady=15)

        frame = tk.Frame(self.parent, bg="white", padx=20, pady=20)
        frame.pack(fill="x", padx=10, pady=10)

        tk.Label(
            frame,
            text="Select Order ID:",
            font=("Arial", 12, "bold"),
            bg="white"
        ).grid(row=0, column=0, padx=10, pady=10)

        self.order_box = ttk.Combobox(
            frame,
            state="readonly",
            width=25
        )
        self.order_box.grid(row=0, column=1, padx=10, pady=10)

        tk.Button(
            frame,
            text="Generate Bill",
            bg="#2563EB",
            fg="white",
            font=("Arial", 11, "bold"),
            command=self.generate_bill
        ).grid(row=0, column=2, padx=10, pady=10)

        self.bill_area = tk.Text(
            self.parent,
            font=("Courier New", 11),
            width=85,
            height=22
        )
        self.bill_area.pack(fill="both", expand=True, padx=10, pady=10)

        # Save Invoice Button
        tk.Button(
            self.parent,
            text="Save Invoice",
            font=("Arial", 11, "bold"),
            bg="#16A34A",
            fg="white",
            padx=20,
            pady=10,
            command=self.save_invoice
        ).pack(pady=10)

        self.load_orders()

    def load_orders(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT order_id FROM orders ORDER BY order_id DESC"
        )
        orders = cursor.fetchall()

        conn.close()

        self.order_box["values"] = [str(row[0]) for row in orders]

        if orders:
            self.order_box.current(0)

    def generate_bill(self):
        order_id = self.order_box.get()

        if not order_id:
            messagebox.showwarning(
                "Warning",
                "Please select an order!"
            )
            return

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT o.order_id, o.order_date, c.name, c.phone,
                   o.total_amount
            FROM orders o
            JOIN customers c ON o.customer_id = c.customer_id
            WHERE o.order_id = ?
        """, (order_id,))

        order = cursor.fetchone()

        if not order:
            conn.close()
            messagebox.showerror("Error", "Order not found!")
            return

        cursor.execute("""
            SELECT f.food_name, oi.quantity, f.price, oi.subtotal
            FROM order_items oi
            JOIN food_menu f ON oi.food_id = f.food_id
            WHERE oi.order_id = ?
        """, (order_id,))

        items = cursor.fetchall()
        conn.close()

        subtotal = order[4]
        gst = subtotal * 0.05
        grand_total = subtotal + gst

        self.bill_area.delete("1.0", tk.END)

        self.bill_area.insert(tk.END, "\n")
        self.bill_area.insert(tk.END, "       RESTAURANT INVOICE\n")
        self.bill_area.insert(tk.END, "=" * 65 + "\n")
        self.bill_area.insert(tk.END, f"Invoice No : {order[0]}\n")
        self.bill_area.insert(tk.END, f"Date       : {order[1]}\n")
        self.bill_area.insert(tk.END, f"Customer   : {order[2]}\n")
        self.bill_area.insert(tk.END, f"Phone      : {order[3]}\n")
        self.bill_area.insert(tk.END, "=" * 65 + "\n")

        self.bill_area.insert(
            tk.END,
            f"{'Food':20} {'Qty':>5} {'Price':>10} {'Amount':>12}\n"
        )
        self.bill_area.insert(tk.END, "-" * 65 + "\n")

        for food, quantity, price, amount in items:
            self.bill_area.insert(
                tk.END,
                f"{food:20} {quantity:>5} "
                f"{price:>10.2f} {amount:>12.2f}\n"
            )

        self.bill_area.insert(tk.END, "-" * 65 + "\n")
        self.bill_area.insert(
            tk.END, f"Subtotal       : Rs. {subtotal:.2f}\n"
        )
        self.bill_area.insert(
            tk.END, f"GST (5%)       : Rs. {gst:.2f}\n"
        )
        self.bill_area.insert(tk.END, "=" * 65 + "\n")
        self.bill_area.insert(
            tk.END, f"Grand Total    : Rs. {grand_total:.2f}\n"
        )
        self.bill_area.insert(tk.END, "=" * 65 + "\n")
        self.bill_area.insert(
            tk.END, "\n       Thank you! Visit Again!\n"
        )

    # Save Invoice Function
    def save_invoice(self):
        invoice = self.bill_area.get("1.0", tk.END).strip()

        if not invoice:
            messagebox.showwarning(
                "Warning",
                "Please generate a bill first!"
            )
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")],
            title="Save Invoice"
        )

        if file_path:
            try:
                with open(file_path, "w", encoding="utf-8") as file:
                    file.write(invoice)

                messagebox.showinfo(
                    "Success",
                    "Invoice saved successfully!"
                )

            except Exception as e:
                messagebox.showerror("Error", str(e))
