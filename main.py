import tkinter as tk
from tkinter import ttk, messagebox

# Import project modules
from database import create_tables, get_connection
from menu import FoodMenu
from customers import CustomerManagement
from order import OrderManagement
from billing import BillingManagement

# Create database tables
create_tables()

# Colors
NAVY = "#172554"
BLUE = "#2563EB"
WHITE = "#FFFFFF"
BG = "#F1F5F9"
TEXT = "#1E293B"
GREEN = "#16A34A"
ORANGE = "#EA580C"

# Login Users
USERS = {
    "admin": ("admin", "admin123", "Admin"),
    "staff": ("staff", "staff123", "Staff"),
    "customer": ("customer", "customer123", "Customer")
}

# ===== BADA LOGIN PAGE - 3 LOGIN =====
def show_big_login():
    win = tk.Tk()
    win.title("Restaurant - Login")
    win.geometry("600x550")
    win.configure(bg="white")

    tk.Label(win, text="🍽️ RESTAURANT", font=("Arial", 28, "bold"), bg="white", fg=NAVY).pack(pady=(30, 5))
    tk.Label(win, text="ORDER MANAGEMENT SYSTEM", font=("Arial", 10, "bold"), bg="white", fg=BLUE).pack(pady=(0, 20))
    tk.Label(win, text="Please Select Your Role to Continue", font=("Arial", 14, "bold"), bg="white").pack(pady=10)

    tk.Button(win, text="👨‍💼  ADMIN LOGIN", bg=NAVY, fg="white", font=("Arial", 14, "bold"), width=30, pady=15,
              command=lambda: open_small_login(win, "admin")).pack(pady=8)
    tk.Button(win, text="🧑‍🍳  STAFF LOGIN", bg=GREEN, fg="white", font=("Arial", 14, "bold"), width=30, pady=15,
              command=lambda: open_small_login(win, "staff")).pack(pady=8)
    tk.Button(win, text="🍔  CUSTOMER LOGIN", bg=ORANGE, fg="white", font=("Arial", 14, "bold"), width=30, pady=15,
              command=lambda: open_small_login(win, "customer")).pack(pady=8)

    tk.Label(win, text="Admin: admin / admin123\nStaff: staff / staff123\nCustomer: customer / customer123", bg="white", fg="gray", font=("Arial", 10)).pack(pady=20)
    win.mainloop()

# ===== CHHOTA LOGIN FORM =====
def open_small_login(main_win, role):
    main_win.destroy()
    login = tk.Tk()
    login.title(f"{role.upper()} Login")
    login.geometry("400x420")
    login.configure(bg="white")

    colors = {"admin": NAVY, "staff": GREEN, "customer": ORANGE}
    tk.Label(login, text=f"{role.upper()} LOGIN", font=("Arial", 22, "bold"), bg="white", fg=colors[role]).pack(pady=30)
    tk.Label(login, text="Username", bg="white", font=("Arial", 11)).pack()
    u = tk.Entry(login, font=("Arial", 12), width=25); u.pack(pady=5)
    tk.Label(login, text="Password", bg="white", font=("Arial", 11)).pack()
    p = tk.Entry(login, font=("Arial", 12), width=25, show="*"); p.pack(pady=5)

    def check():
        user, pwd, label = USERS[role]
        if u.get() == user and p.get() == pwd:
            login.destroy()
            open_dashboard(label)
        else:
            messagebox.showerror("Error", f"Galat {role} ID / Password hai!")

    tk.Button(login, text="LOGIN", bg=colors[role], fg="white", font=("Arial", 12, "bold"), width=22, pady=8, command=check).pack(pady=20)
    tk.Button(login, text="⬅ BACK", bg="white", font=("Arial", 10), command=lambda: [login.destroy(), show_big_login()]).pack()
    login.mainloop()

# ===== DASHBOARD =====
def open_dashboard(role_name):
    root = tk.Tk()
    root.title(f"Restaurant Order Management System - {role_name}")
    root.geometry("1250x750")
    root.minsize(1050, 650)
    root.configure(bg="#F1F5F9")

    # --- ADMIN / STAFF STATS ---
    def get_statistics():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM orders")
        orders = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM customers")
        customers = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM food_menu")
        food = cursor.fetchone()[0]
        cursor.execute("SELECT COALESCE(SUM(total_amount), 0) FROM orders")
        sales = cursor.fetchone()[0]
        conn.close()
        return orders, customers, food, sales

    # --- CUSTOMER STATS - SIRF USKE ORDERS ---
    def get_customer_statistics():
        conn = get_connection()
        cursor = conn.cursor()
        # NOTE: Demo me 1 customer login hai, isliye saare orders usi ke maane gaye hai.
        # Real project me yahan WHERE customer_id = ? lagta hai.
        cursor.execute("SELECT COUNT(*) FROM orders")
        my_orders = cursor.fetchone()[0]
        cursor.execute("SELECT COALESCE(SUM(total_amount), 0) FROM orders")
        my_spent = cursor.fetchone()[0]
        # Recent Orders List
        cursor.execute("SELECT id, total_amount, order_date FROM orders ORDER BY id DESC LIMIT 10")
        my_list = cursor.fetchall()
        conn.close()
        return my_orders, my_spent, my_list

    def clear_content():
        for widget in content.winfo_children():
            widget.destroy()

    # Dashboard Page - AB ROLE KE HISAB SE ALAG HOGA
    def show_dashboard():
        clear_content()
        tk.Label(content, text=f"Dashboard - {role_name}", font=("Arial", 24, "bold"), bg=BG, fg=TEXT).pack(anchor="w", pady=(0, 20))

        # ===== AGAR CUSTOMER HAI TO SIRF USKA DASHBOARD =====
        if role_name == "Customer":
            my_orders, my_spent, my_list = get_customer_statistics()

            cards = tk.Frame(content, bg=BG)
            cards.pack(fill="x")
            # Card 1 - My Orders
            card1 = tk.Frame(cards, bg=WHITE, highlightbackground="#E2E8F0", highlightthickness=1)
            card1.pack(side="left", fill="both", expand=True, padx=8, pady=5)
            tk.Label(card1, text="My Total Orders", font=("Arial", 12), bg=WHITE, fg="#64748B").pack(pady=(18, 5))
            tk.Label(card1, text=str(my_orders), font=("Arial", 22, "bold"), bg=WHITE, fg=BLUE).pack(pady=(0, 18))

            # Card 2 - My Total Spent
            card2 = tk.Frame(cards, bg=WHITE, highlightbackground="#E2E8F0", highlightthickness=1)
            card2.pack(side="left", fill="both", expand=True, padx=8, pady=5)
            tk.Label(card2, text="My Total Spent", font=("Arial", 12), bg=WHITE, fg="#64748B").pack(pady=(18, 5))
            tk.Label(card2, text=f"Rs. {my_spent:.2f}", font=("Arial", 22, "bold"), bg=WHITE, fg=GREEN).pack(pady=(0, 18))

            # Welcome Box
            welcome = tk.Frame(content, bg=WHITE)
            welcome.pack(fill="x", pady=20, padx=8)
            tk.Label(welcome, text="Welcome Customer! 👋", font=("Arial", 19, "bold"), bg=WHITE, fg=NAVY).pack(anchor="w", padx=25, pady=(25, 10))
            tk.Label(welcome, text="Yahan aap apne orders aur total kharcha dekh sakte ho.", font=("Arial", 12), bg=WHITE, fg="#64748B").pack(anchor="w", padx=25, pady=(0, 25))

            # My Recent Orders Table
            tk.Label(content, text="My Recent Orders", font=("Arial", 16, "bold"), bg=BG, fg=TEXT).pack(anchor="w", pady=(10, 10), padx=8)
            tree = ttk.Treeview(content, columns=("ID", "Amount", "Date"), show="headings", height=8)
            tree.heading("ID", text="Order ID")
            tree.heading("Amount", text="Price (Rs.)")
            tree.heading("Date", text="Date")
            tree.column("ID", width=100, anchor="center")
            tree.column("Amount", width=200, anchor="center")
            tree.column("Date", width=300, anchor="center")
            tree.pack(fill="x", padx=8)
            for row in my_list:
                tree.insert("", "end", values=(row[0], f"Rs. {row[1]:.2f}", row[2]))

            return # Customer ka kaam yahin khatam, neeche wala Admin code nahi chalega

        # ===== ADMIN / STAFF KE LIYE PURANA DASHBOARD =====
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
            card = tk.Frame(cards, bg=WHITE, highlightbackground="#E2E8F0", highlightthickness=1)
            card.pack(side="left", fill="both", expand=True, padx=8, pady=5)
            tk.Label(card, text=title, font=("Arial", 12), bg=WHITE, fg="#64748B").pack(pady=(18, 5))
            tk.Label(card, text=str(value), font=("Arial", 22, "bold"), bg=WHITE, fg=color).pack(pady=(0, 18))

        welcome = tk.Frame(content, bg=WHITE)
        welcome.pack(fill="x", pady=30, padx=8)
        tk.Label(welcome, text="Welcome to Restaurant Management System!", font=("Arial", 19, "bold"), bg=WHITE, fg=NAVY).pack(anchor="w", padx=25, pady=(25, 10))
        tk.Label(welcome, text="Manage your food menu, customers, orders and billing easily.", font=("Arial", 12), bg=WHITE, fg="#64748B").pack(anchor="w", padx=25, pady=(0, 25))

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

    # Main Layout
    main_frame = tk.Frame(root, bg=BG)
    main_frame.pack(fill="both", expand=True)

    sidebar = tk.Frame(main_frame, bg=NAVY, width=240)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    tk.Label(sidebar, text="RESTAURANT", font=("Arial", 20, "bold"), bg=NAVY, fg=WHITE).pack(pady=(30, 5))
    tk.Label(sidebar, text="ORDER MANAGEMENT", font=("Arial", 9, "bold"), bg=NAVY, fg="#93C5FD").pack(pady=(0, 10))
    tk.Label(sidebar, text=f"Login As: {role_name}", font=("Arial", 11, "bold"), bg=NAVY, fg="yellow").pack(pady=(0, 20))

    if role_name == "Customer":
        pages = [("Dashboard", show_dashboard), ("Food Menu", lambda: show_page("Food Menu")), ("Orders", lambda: show_page("Orders"))]
    elif role_name == "Staff":
        pages = [("Dashboard", show_dashboard), ("Food Menu", lambda: show_page("Food Menu")), ("Orders", lambda: show_page("Orders")), ("Billing", lambda: show_page("Billing"))]
    else:
        pages = [("Dashboard", show_dashboard), ("Food Menu", lambda: show_page("Food Menu")), ("Customers", lambda: show_page("Customers")), ("Orders", lambda: show_page("Orders")), ("Billing", lambda: show_page("Billing"))]

    for name, command in pages:
        btn = tk.Button(sidebar, text="   " + name, font=("Arial", 12, "bold"), bg=NAVY, fg=WHITE, activebackground=BLUE, activeforeground=WHITE, relief="flat", anchor="w", padx=20, pady=15, command=command, cursor="hand2")
        btn.pack(fill="x", padx=10, pady=3)

    tk.Button(sidebar, text="   Logout", font=("Arial", 12, "bold"), bg="#991B1B", fg=WHITE, relief="flat", anchor="w", padx=20, pady=15, command=lambda: [root.destroy(), show_big_login()], cursor="hand2").pack(side="bottom", fill="x", padx=10, pady=20)

    right_frame = tk.Frame(main_frame, bg=BG)
    right_frame.pack(side="left", fill="both", expand=True)

    header = tk.Frame(right_frame, bg=WHITE, height=70)
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(header, text="Restaurant Order Management System", font=("Arial", 17, "bold"), bg=WHITE, fg=NAVY).pack(side="left", padx=25, pady=20)
    tk.Label(header, text="Nizamuddin Ansari - " + role_name, font=("Arial", 10, "bold"), bg=WHITE, fg=BLUE).pack(side="right", padx=25)

    content = tk.Frame(right_frame, bg=BG)
    content.pack(fill="both", expand=True, padx=25, pady=25)

    show_dashboard()
    root.mainloop()

# ===== START YAHAN SE HOGA =====
show_big_login()