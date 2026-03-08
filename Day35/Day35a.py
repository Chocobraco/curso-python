# Objective: Build a GUI-based Expense Tracker App that allows users to:

#Add new expenses with category, amount, and description.
#Display expense history in a Listbox.
#Delete expenses from the list.
#Save and load expenses from a file.
#Calculate and display total expenses.


#Core Features:
#User-friendly GUI with Tkinter widgets.
#Validation for numerical inputs.
#Persistent data storage using a CSV file.
#Total expense calculation.
#Ability to delete specific expenses.

# Key GUI Components:
# Entry Widgets: For entering expense details.
# Dropdown (OptionMenu): For selecting expense categories.
# Listbox: For displaying added expenses.
# Labels: To display dynamic updates (e.g., Total Expenses).
# Buttons: For adding, deleting, clearing, and exporting data.


""" DESAFIO
1. agregar campos de fechas para registrar fecha de gasto
2. implementar funcionalidad de busqueda para buscar gastos particulares
3. exportar gastos a archivo pdf
"""
import tkinter as tk
from tkinter import messagebox, ttk
import csv
import os

# expense tracker app
EXPENSE_FILE= "expenses.csv"

#create main app window
root = tk.Tk()
root.title("Expense tracker app")
root.geometry("600x600")
root.configure(bg="#f0f4c3")

# EXPENSE data list
expenses = []

# load existing expenses from CSV
def load_expenses():
	if os.path.exists(EXPENSE_FILE)
		with open(EXPENSE_FILE, newline='') as csvfile:
			reader = csv.reader(csvfile)
			for row in reader:
				expenses.append(row)
				expense_listbox.insert(tk.END, f"{row[0]} | ${row[1]} | {row[2]}")

# save expenses to CSV
def save_expenses():
	with open(EXPENSE_FILE, "w", newline='') as csvfile:
		writer = csv.writer(csvfile)
		for expense in expenses:
			writer.writerow(expense)

#add expense
def add_expense():
	category = category_var.get()
	amount = amount_var.get()
	description = description_var.get()

	if not amount.isdigit() or not category or not description:
		messagebox.showerror("Invalid Input", "Please enter valid expense details")
		return

	expenses.append([category, amount, description])
	expense_listbox.insert(tk.END, f"{category} | ${amount} | {description}")
	calculate_total()
	clear_inputs()
	save_expenses()

# delete selected expenses
def delete_expense():
	selected = expense_listbox.curselection()
	if not selected:
		messagebox.showerror("Error", "Please select an expense to delete. ")
		return

	index = selected[0]
	del expenses[index]
	expense_listbox.delete(index)
	calculate_total()
	save_expenses()

# clear all inputs
def clear_inputs():
	category_var.set("Select category")
	amount_entry.delete(0, tk.END)
	description_entry.delete(0, tk.END)

# calculate total expenses
def calculate_total():
	total = sum(float(expense[1]) for expense in expenses)
	tatal_label.config(text=f"Total expenses: ${total:.2f}")

# clear all expenses
def clear_all():
	if messagebox.askyesno("Confirm", "Are you sure you want to clear all expenses?")
		expenses.clear()
		expense_listbox.delete(0, tk.END)
		calculate_total()
		save_expenses()

# --- GUI Layout ---

#title
title_label = tk.Label(root, text="Expense Tracker", font=("Arial", 24), bg="#f0f4c3")
title_label.pack(pady=10)

# input frame
input_frame = tk.Frame(root, bg="#f0f4c3")
input_frame.pack(pady=10)

# Category
category_label = tk.Label(input_frame, text="Category: ", font=("Arial", 12), bg="#f0f4c3")
category_label.grid(row=0, column=0, padx=5, pady=5)
category_var = tk.StringVar(value="Select Category")
category_dropdown = ttk.Combobox(input_frame, textvariable=category_var, values=["Food", "Transport", "Rent", "Utilities", "Other"])
category_dropdown.grid(row=0, column=1, padx=5, pady=5)

# Amount
amount_label = tk.Label(input_frame, text="Amount ($): ", font=("Arial", 12), bg="#f0f4c3")
amount_label.grid(row=1, column=0, padx=5, pady=5)
amount_entry = tk.Entry(input_frame, font=("Arial", 12))
amount_entry.grid(row=1, column=0, padx=5, pady=5)

# Description
description_label = tk.Label(input_frame, text="Description: ", font=("Arial", 12), bg="#f0f4c3")
description_label.grid(row=2, column=0, padx=5, pady=5)
description_entry = tk.Entry(input_frame, font=("Arial", 12))
description_entry.grid(row=2, column=1, padx=5, pady=5)

# buttons
# frame btn - add btn - delete btn - clear btn
btn_frame = tk.Frame(root, bg="#f0f4c3")
btn_frame.pack(pady=5)

add_btn = tk.Button(btn_frame, text="Add Expense", command=add_expense, bg="#4caf50", fg="black")
add_btn.grid(row=0, column=0, padx=5)

delete_button = tk.Button(btn_frame, text="Delete Expense", command=delete_expense, bg="#f44336", fg="black")
delete_button.grid(row=0, column=1, padx=5)

clear_button = tk.Button(btn_frame, text="Clear All", command=clear_all, bg="#607d8b", fg="black")
clear_button.grid(row=0, column=2, padx=5)

# scrollbar
# frame scrollbar - scrollbar - listbox - 
frame = tk.Frame(root)
frame.pack(pady=5)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

expense_listbox = tk.Listbox(frame, widht=50, height=15, yscrollcommand=scrollbar.set, font=("Arial", 12))
expense_listbox.pack()

scrollbar.config(command=expense_listbox.yview)

# Total Label
total_label = tk.Label(root, text="Total Expenses: $0.00", font=("Arial", 14), bg="#f0f4c3")
total_label.pack(pady=10)

# Load Previous Data
load_expenses()
calculate_total()

# Exit Button
exit_button = tk.Button(root, text="Exit", command=root.destroy, bg="#d32f2f", fg="black")
exit_button.pack(pady=10)

# Run Application
root.mainloop()