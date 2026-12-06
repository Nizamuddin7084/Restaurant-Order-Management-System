
import tkinter as tk
from tkinter import ttk, messagebox

# Import project modules
from database import create_tables, get_connection
from menu import FoodMenu
from customers import CustomerManagement
from order import OrderManagement
from billing import BillingManagement
from tkinter import ttk, messagebox
from tkinter import ttk, messagebox, filedialog

# Create database tables
create_tables()

# Main Window
root = tk.Tk()
root.title("Restaurant Order Management System")
root.geometry("1250x750")
root.minsize(1050, 650)
root.configure(bg="#F1F5F9")

# Colors
NAVY = "#172554"
BLUE = "#2563EB"
WHITE = "#FFFFFF"
BG = "#F1F5F9"
TEXT = "#1E293B"
GREEN = "#16A34A"
ORANGE = "#EA580C"


# Dashboard Statistics
def get_statistics():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM orders")
    orders = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM customers")
    customers = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM food_menu")
    food = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COALESCE(SUM(total_amount), 0) FROM orders"
    )
    sales = cursor.fetchone()[0]

    conn.close()

    return orders, customers, food, sales


# Clear Main Content
def clear_content():
    for widget in content.winfo_children():
        widget.destroy()


# Dashboard Page
def show_dashboard():
    clear_content()

    tk.Label(
        content,
        text="Dashboard",
        font=("Arial", 24, "bold"),
        bg=BG,
        fg=TEXT
    ).pack(anchor="w", pady=(0, 20))

    orders, customers, food, sales = get_statistics()

    stats = [
        ("Total Orders", orders, BLUE),
        ("Customers", customers, GREEN),
        ("Food Items", food, ORANGE),
        ("Total Sales", f"Rs. {sales:.2f}", "#7C3AED")
    ]

    cards = tk.Frame(content, bg=BG)
    cards.pack(fill="x")

    for title, value, color in stats:
        card = tk.Frame(
            cards,
            bg=WHITE,
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )
        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=8,
            pady=5
        )

        tk.Label(
            card,
            text=title,
            font=("Arial", 12),
            bg=WHITE,
            fg="#64748B"
        ).pack(pady=(18, 5))

        tk.Label(
            card,
            text=str(value),
            font=("Arial", 22, "bold"),
            bg=WHITE,
            fg=color
        ).pack(pady=(0, 18))

    # Welcome Section
    welcome = tk.Frame(content, bg=WHITE)
    welcome.pack(fill="x", pady=30, padx=8)

    tk.Label(
        welcome,
        text="Welcome to Restaurant Management System!",
        font=("Arial", 19, "bold"),
        bg=WHITE,
        fg=NAVY
    ).pack(anchor="w", padx=25, pady=(25, 10))

    tk.Label(
        welcome,
        text="Manage your food menu, customers, orders and billing easily.",
        font=("Arial", 12),
        bg=WHITE,
        fg="#64748B"
    ).pack(anchor="w", padx=25, pady=(0, 25))


# Navigation Page Handler
def show_page(page):
    clear_content()

    if page == "Food Menu":
        FoodMenu(content)

    elif page == "Customers":
        CustomerManagement(content)

    elif page == "Orders":
        OrderManagement(content)

    elif page == "Billing":
     BillingManagement(content)

    tk.Button(
               self.parent,
            text="Save Invoice",
            font=("Arial", 11, "bold"),
            bg="#16A34A",
            fg="white",
            padx=20,
            pady=10,
            command= self.save_invoice
        ).pack(pady=10)


    tk.Label(
            content,
            text="Billing module will be developed next.",
            font=("Arial", 13),
            bg=BG,
            fg="#64748B"
        ).pack(anchor="w")


# Main Layout
main_frame = tk.Frame(root, bg=BG)
main_frame.pack(fill="both", expand=True)

# Sidebar
sidebar = tk.Frame(main_frame, bg=NAVY, width=240)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(
    sidebar,
    text="RESTAURANT",
    font=("Arial", 20, "bold"),
    bg=NAVY,
    fg=WHITE
).pack(pady=(30, 5))

tk.Label(
    sidebar,
    text="ORDER MANAGEMENT",
    font=("Arial", 9, "bold"),
    bg=NAVY,
    fg="#93C5FD"
).pack(pady=(0, 30))


# Navigation Buttons
pages = [
    ("Dashboard", show_dashboard),
    ("Food Menu", lambda: show_page("Food Menu")),
    ("Customers", lambda: show_page("Customers")),
    ("Orders", lambda: show_page("Orders")),
    ("Billing", lambda: show_page("Billing"))
]

for name, command in pages:
    btn = tk.Button(
        sidebar,
        text="   " + name,
        font=("Arial", 12, "bold"),
        bg=NAVY,
        fg=WHITE,
        activebackground=BLUE,
        activeforeground=WHITE,
        relief="flat",
        anchor="w",
        padx=20,
        pady=15,
        command=command,
        cursor="hand2"
    )
    btn.pack(fill="x", padx=10, pady=3)


# Exit Button
tk.Button(
    sidebar,
    text="   Exit Application",
    font=("Arial", 12, "bold"),
    bg="#991B1B",
    fg=WHITE,
    relief="flat",
    anchor="w",
    padx=20,
    pady=15,
    command=root.destroy,
    cursor="hand2"
).pack(side="bottom", fill="x", padx=10, pady=20)


# Right Side
right_frame = tk.Frame(main_frame, bg=BG)
right_frame.pack(side="left", fill="both", expand=True)

# Header
header = tk.Frame(right_frame, bg=WHITE, height=70)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="Restaurant Order Management System",
    font=("Arial", 17, "bold"),
    bg=WHITE,
    fg=NAVY
).pack(side="left", padx=25, pady=20)

tk.Label(
    header,
    text="Nizamuddin Ansari",
    font=("Arial", 10, "bold"),
    bg=WHITE,
    fg=BLUE
).pack(side="right", padx=25)


# Main Content
content = tk.Frame(right_frame, bg=BG)
content.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=25
)

# Show Dashboard Initially
show_dashboard()

# Run Application
root.mainloop()
