import tkinter as tk

#Main Window
root = tk.Tk()
root.title("Input Validation")
root.geometry("300x200")

# Input Field
entry = tk.Entry(root, width=25)
entry.pack(pady=10)

# validate input
def validate_input():
	try:
		value = float(entry.get())
		print(f" Valid input: {value}")
	except ValueError:
		print(f"Invalid input. Please enter a number.")

button = tk.Button(root, text="Validate", command=validate_input)
button.pack(pady=10)

root.mainloop()