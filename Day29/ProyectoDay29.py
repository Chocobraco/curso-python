"""
1. Acepte entradas de usuario (nombre)
2. muestre un saludo personalizado
3. incluya boton de reinicio para borrar entrada
"""

#DESAFIO
"""
1. agregar menu desplegable para seleccionar idioma de saludo
2. permitir hacer cambio de modo claro y modo oscuro
3. agregar animaciones al mostrar saludo
"""
import tkinter as tk

#ventana principal
root = tk.Tk()
root.title("Simple GUI App")
root.geometry("800x500")
root.configure(bg="#f0f0f0")

#add widgets
title_label = tk.Label(root, text="Welcome to My Gui App!", font=("Arial", 18), bg="#f0f0f0")
title_label.pack(pady=20)

name_label = tk.Label(root, text="Enter your name", font=("Arial", 12), bg="#f0f0f0")
name_label.pack()

name_entry = tk.Entry(root, font=("Arial", 12), width=30)
name_entry.pack(pady=10)

#greeting function
def greet_user():
	name = name_entry.get()
	if name:
		greeting_label.config(text=f"Hello, {name}!", fg="green")
	else:
		greeting_label.config(text="Please enter your name!", fg="red")

# reset function
def reset():
	name_entry.delete(0, tk.END)
	greeting_label.config(text="")

# greet button
greet_button = tk.Button(root, text="Greet Me", command=greet_user, font=("Arial", 12), bg="#4CAF50", fg="white")
greet_button.pack(pady=10)

# reset button
reset_button = tk.Button(root, text="Reset", command=reset, font=("Arial", 12), bg="#f44336", fg="white")
reset_button.pack(pady=5)

# greeting_label
greeting_label = tk.Label(root, text="", font=("Arial", 14), bg="#f0f0f0")
greeting_label.pack(pady=20)

# inicio el bucle GUI
root.mainloop()