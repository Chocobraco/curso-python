# AÑADIR WIDGETS

import tkinter as tk

#ventana principal
root = tk.Tk()
root.title("My First GUI App")
root.geometry("800x500")

# add label
label = tk.Label(root, text="Hello, Tkinter", font=("Arial", 14))
label.pack(pady=10)

# add entry
entry = tk.Entry(root, width = 20)
entry.pack(pady=10)

# add botton
def on_click():
	text = entry.get()
	label.config(text=f"Hello, {text}")

button = tk.Button(root, text="Click Me", command=on_click)
button.pack(pady=10)

# inicio el bucle GUI
root.mainloop()