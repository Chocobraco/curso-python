import tkinter as tk
from tkinter import messagebox
"""
DESAFIO
1. agregar categorias de imc y consejos
2. implementar rastreador de historial para ver multiples calculo de imc
3. permitir cambiar entre unidades metricas e imperiales
"""

#Main Window
root = tk.Tk()
root.title("Calculate IMC")
root.geometry("300x200")
root.configure(bg="#f0f4c3")

# title label
title_label = tk.Label(root, text="BMI Calculator", font=("Arial", 20), bg="#f0f4c3")
title_label.pack(pady=20)

#weight
peso_label = tk.Label(root, text="Peso en kg: ", font=("Arial", 12), bg="#f0f4c3")
peso_label.pack()

peso_entry = tk.Entry(root, font=("Arial", 12), width=15)
peso_entry.pack(pady=5)

#height
altura_label = tk.Label(root, text="Altura en m: ", font=("Arial", 12), bg="#f0f4c3")
altura_label.pack()

altura_entry = tk.Entry(root, font=("Arial", 12), width=15)
altura_entry.pack(pady=5)

# result
resultado = tk.Label(root, text=f"Tu IMC es: ", font=("Arial", 14), bg="#f0f4c3")
resultado.pack()

# funcion calcular imc
def calculate_imc():
	try:
		peso = float(peso_entry.get())
		altura = float(altura_entry.get())

		if peso <= 0 or altura <= 0:
			raise ValueError("Weight and height must be positive number")

		imc = peso / (altura**2)
		status = "" #
		if imc < 18.5:
			status = "UnderWeight"
		elif 18.5 <= imc < 24.9:
			status = "Normal weight"
		elif 25 <= imc < 29.9:
			status = "OverWeight"
		else:
			status = "Obesity"


		resultado.config(text=f"Tu IMC es: {imc:.2f}\nStatus: {status}", fg="green")

	except ValueError:
		messagebox.showerror("Invalid input", "please enter valid numbers for weight and height")

# buttons

calculate_button = tk.Button(root, text="Calculate imc", command=calculate_imc, font=("Arial", 12), bg="#4caf50", fg="black")
calculate_button.pack(pady=10)


reset_button = tk.Button(root, text="Reset", command=lambda: [peso_entry.delete(0, tk.END), altura_entry.delete(0, tk.END), resultado.config(text="")], font=("Arial", 12), bg="#f44336", fg="white")
reset_button.pack(pady=5)

root.mainloop()