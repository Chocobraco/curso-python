# AÑADIR WIDGETS

import tkinter as tk

#ventana principal
root = tk.Tk()
root.title("My First GUI App")
root.geometry("800x500")

#add widgets
label = tk.Label(root, text="Enter your name: ")
label.pack()

entry = tk.Entry(root)
entry.pack()

def greet():
	name = entry.get()
	label.config(text=f"Hello, {name}")

button = tk.Button(root, text="Greet", command=greet)
button.pack()

# inicio el bucle GUI
root.mainloop()