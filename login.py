import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Restaurant Login")
root.geometry("400x500")
root.configure(bg="white")

tk.Label(root, text="RESTAURANT", font=("Arial", 26, "bold"), bg="white", fg="#1e3a8a").pack(pady=30)
tk.Label(root, text="Select Your Login Type", font=("Arial", 12), bg="white", fg="gray").pack(pady=10)

# --- ADMIN WINDOW - Usi ke andar khulega ---
def open_admin():
    win = tk.Toplevel(root)
    win.title("Admin Login")
    win.geometry("400x450")
    win.configure(bg="white")
    tk.Label(win, text="ADMIN LOGIN", font=("Arial", 22, "bold"), bg="white", fg="#1e3a8a").pack(pady=25)
    tk.Label(win, text="Username", bg="white").pack()
    u = tk.Entry(win, font=("Arial", 12)); u.pack()
    tk.Label(win, text="Password", bg="white").pack()
    p = tk.Entry(win, font=("Arial", 12), show="*"); p.pack()
    def check():
        if u.get()=="admin" and p.get()=="admin123":
            messagebox.showinfo("Success", "Welcome Admin!")
            win.destroy()
        else:
            messagebox.showerror("Error", "Galat ID hai!")
    tk.Button(win, text="LOGIN AS ADMIN", bg="#1e3a8a", fg="white", font=("Arial", 11, "bold"), width=20, pady=8, command=check).pack(pady=25)

# --- STAFF WINDOW ---
def open_staff():
    win = tk.Toplevel(root)
    win.title("Staff Login")
    win.geometry("400x450")
    win.configure(bg="white")
    tk.Label(win, text="STAFF LOGIN", font=("Arial", 22, "bold"), bg="white", fg="#16a34a").pack(pady=25)
    tk.Label(win, text="Staff ID", bg="white").pack()
    u = tk.Entry(win, font=("Arial", 12)); u.pack()
    tk.Label(win, text="Password", bg="white").pack()
    p = tk.Entry(win, font=("Arial", 12), show="*"); p.pack()
    def check():
        if u.get()=="staff" and p.get()=="staff123":
            messagebox.showinfo("Success", "Welcome Staff!")
            win.destroy()
        else:
            messagebox.showerror("Error", "Galat ID hai!")
    tk.Button(win, text="LOGIN AS STAFF", bg="#16a34a", fg="white", font=("Arial", 11, "bold"), width=20, pady=8, command=check).pack(pady=25)

# --- CUSTOMER WINDOW ---
def open_customer():
    win = tk.Toplevel(root)
    win.title("Customer Login")
    win.geometry("400x450")
    win.configure(bg="white")
    tk.Label(win, text="CUSTOMER LOGIN", font=("Arial", 22, "bold"), bg="white", fg="#ea580c").pack(pady=25)
    tk.Label(win, text="Phone / Email", bg="white").pack()
    u = tk.Entry(win, font=("Arial", 12)); u.pack()
    tk.Label(win, text="Password", bg="white").pack()
    p = tk.Entry(win, font=("Arial", 12), show="*"); p.pack()
    def check():
        if u.get()=="customer" and p.get()=="customer123":
            messagebox.showinfo("Success", "Welcome Customer!")
            win.destroy()
        else:
            messagebox.showerror("Error", "Galat ID hai!")
    tk.Button(win, text="LOGIN AS CUSTOMER", bg="#ea580c", fg="white", font=("Arial", 11, "bold"), width=20, pady=8, command=check).pack(pady=25)

tk.Button(root, text="ADMIN LOGIN", bg="#1e3a8a", fg="white", font=("Arial", 12, "bold"), width=25, pady=10, command=open_admin).pack(pady=15)
tk.Button(root, text="STAFF LOGIN", bg="#16a34a", fg="white", font=("Arial", 12, "bold"), width=25, pady=10, command=open_staff).pack(pady=15)
tk.Button(root, text="CUSTOMER LOGIN", bg="#ea580c", fg="white", font=("Arial", 12, "bold"), width=25, pady=10, command=open_customer).pack(pady=15)

root.mainloop()