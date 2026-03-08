import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Simple login")
root.geometry("300x200")

#user credentials
USERNAME = "admin"
PASSWORD = "password123"

#Labels and entry fields
tk.Label(root, text="Username: ").pack()
username_entry = tk.Entry(root)
username_entry.pack()

tk.Label(root, text="Password: ").pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack()

# authentication function
def login():
	username = username_entry.get()
	password = password_entry.get()
	if username == USERNAME and password == PASSWORD:
		messagebox.showinfo("Login success", "Welcome, admin!")
	else:
		messagebox.showerror("Login Failed", "Invalid username or password.")

# login button
login_btn = tk.Button(root, text="Login", command=login)
login_btn.pack(pady=10)

root.mainloop()