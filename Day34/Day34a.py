import tkinter as tk

root = tk.Tk()
root.title("Listbox Example")
root.geometry("300x300")

# ListBox Widget
listbox = tk.ListBox(root)
listbox.pack()

# Add items to ListBox
listbox.insert(tk.END, "Task 1")
listbox.insert(tk.END, "Task 2")

# Get Selected Item

def get_selected():
	selected = listbox.get(tk.ACTIVE)
	print("Selected: ", selected)

button = tk.Button(root, text="Get Selected", command=get_selected)
button.pack(pady=10)

root.mainloop()
