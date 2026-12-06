import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Customer Login")
root.geometry("400x450")
root.configure(bg="white")

tk.Label(root, text="CUSTOMER LOGIN", font=("Arial", 24, "bold"), bg="white", fg="#ea580c").pack(pady=30)
tk.Label(root, text="Phone / Email", bg="white").pack()
u = tk.Entry(root, font=("Arial", 12), width=25); u.pack()
tk.Label(root, text="Password", bg="white").pack()
p = tk.Entry(root, font=("Arial", 12), width=25, show="*"); p.pack()

def open_customer_dashboard():
    root.destroy()
    dash = tk.Tk()
    dash.title("Customer Dashboard")
    dash.geometry("500x500")
    dash.configure(bg="white")
    tk.Label(dash, text="WELCOME CUSTOMER", font=("Arial", 22, "bold"), bg="white", fg="#ea580c").pack(pady=20)
    tk.Label(dash, text="today order book item", font=("Arial", 14), bg="white").pack()
    tk.Button(dash, text="🍕 Pizza - ₹199", font=("Arial", 12, "bold"), bg="#fff7ed", width=30, pady=10).pack(pady=10)
    tk.Button(dash, text="🍔 Burger - ₹99", font=("Arial", 12, "bold"), bg="#fff7ed", width=30, pady=10).pack(pady=5)
    tk.Button(dash, text="🍜 Noodles - ₹149", font=("Arial", 12, "bold"), bg="#fff7ed", width=30, pady=10).pack(pady=5)
    tk.Button(dash, text="LOGOUT", bg="red", fg="white", font=("Arial", 11, "bold"), width=20, command=dash.destroy).pack(pady=20)
    dash.mainloop()

def check():
    if u.get()=="customer" and p.get()=="customer123":
        open_customer_dashboard()
    else:
        messagebox.showerror("Error", "Galat ID hai!")

tk.Button(root, text="LOGIN AS CUSTOMER", bg="#ea580c", fg="white", font=("Arial", 12, "bold"), width=22, pady=8, command=check).pack(pady=30)
tk.Label(root, text="ID: customer / Pass: customer123", bg="white", fg="gray").pack()
root.mainloop()