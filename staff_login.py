import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Staff Login")
root.geometry("400x450")
root.configure(bg="white")

tk.Label(root, text="STAFF LOGIN", font=("Arial", 24, "bold"), bg="white", fg="#16a34a").pack(pady=30)
tk.Label(root, text="Staff ID", bg="white").pack()
u = tk.Entry(root, font=("Arial", 12), width=25); u.pack()
tk.Label(root, text="Password", bg="white").pack()
p = tk.Entry(root, font=("Arial", 12), width=25, show="*"); p.pack()

def open_staff_dashboard():
    root.destroy()
    dash = tk.Tk()
    dash.title("Staff Dashboard")
    dash.geometry("500x500")
    dash.configure(bg="white")
    tk.Label(dash, text="STAFF DASHBOARD", font=("Arial", 22, "bold"), bg="white", fg="#16a34a").pack(pady=20)
    tk.Label(dash, text="Welcome Staff!", font=("Arial", 14), bg="white").pack()
    tk.Label(dash, text="Pending Orders: 8", font=("Arial", 12, "bold"), bg="#dbeafe", width=30, pady=10).pack(pady=10)
    tk.Label(dash, text="Completed Orders: 37", font=("Arial", 12, "bold"), bg="#dcfce7", width=30, pady=10).pack(pady=5)
    tk.Button(dash, text="New Order", bg="#16a34a", fg="white", font=("Arial", 11, "bold"), width=20, pady=8).pack(pady=10)
    tk.Button(dash, text="LOGOUT", bg="red", fg="white", font=("Arial", 11, "bold"), width=20, command=dash.destroy).pack(pady=10)
    dash.mainloop()

def check():
    if u.get()=="staff" and p.get()=="staff123":
        open_staff_dashboard()
    else:
        messagebox.showerror("Error", "Galat ID hai!")

tk.Button(root, text="LOGIN AS STAFF", bg="#16a34a", fg="white", font=("Arial", 12, "bold"), width=22, pady=8, command=check).pack(pady=30)
tk.Label(root, text="ID: staff / Pass: staff123", bg="white", fg="gray").pack()
root.mainloop()