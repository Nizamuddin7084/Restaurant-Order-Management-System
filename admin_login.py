import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Admin Login")
root.geometry("400x450")
root.configure(bg="white")

tk.Label(root, text="ADMIN LOGIN", font=("Arial", 24, "bold"), bg="white", fg="#1e3a8a").pack(pady=30)
tk.Label(root, text="Username", bg="white").pack()
u = tk.Entry(root, font=("Arial", 12), width=25); u.pack()
tk.Label(root, text="Password", bg="white").pack()
p = tk.Entry(root, font=("Arial", 12), width=25, show="*"); p.pack()

def open_admin_dashboard():
    root.destroy() # Login band
    dash = tk.Tk()
    dash.title("Admin Dashboard")
    dash.geometry("500x500")
    dash.configure(bg="white")
    tk.Label(dash, text="ADMIN DASHBOARD", font=("Arial", 22, "bold"), bg="white", fg="#1e3a8a").pack(pady=20)
    tk.Label(dash, text="Welcome Admin!", font=("Arial", 14), bg="white").pack()
    # 3 Box
    tk.Label(dash, text="Total Staff: 12", font=("Arial", 12, "bold"), bg="#dbeafe", width=30, pady=10).pack(pady=10)
    tk.Label(dash, text="Total Orders Today: 45", font=("Arial", 12, "bold"), bg="#dcfce7", width=30, pady=10).pack(pady=5)
    tk.Label(dash, text="Total Revenue: ₹15,000", font=("Arial", 12, "bold"), bg="#fef9c3", width=30, pady=10).pack(pady=5)
    tk.Button(dash, text="LOGOUT", bg="red", fg="white", font=("Arial", 11, "bold"), width=20, command=dash.destroy).pack(pady=20)
    dash.mainloop()

def check():
    if u.get()=="admin" and p.get()=="admin123":
        open_admin_dashboard()
    else:
        messagebox.showerror("Error", "Galat ID hai!")

tk.Button(root, text="LOGIN AS ADMIN", bg="#1e3a8a", fg="white", font=("Arial", 12, "bold"), width=22, pady=8, command=check).pack(pady=30)
tk.Label(root, text="ID: admin / Pass: admin123", bg="white", fg="gray").pack()
root.mainloop()