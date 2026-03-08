"""
1. add tareas dinamicamente
2. add eliminar tareas seleccionadas
3. borrar todas las tareas
4. incluir barra de desplazamiento a la izquierda
"""

"""
DESAFIO
1. add nivel de prioridad de tareas (alta/media/baja)
2. implementar categoria de tareas
3. permitir persistencia de tareas usando archivo para guardar task
"""

import tkinter as tk
from tkinter import messagebox

root=tk.Tk()
root.title("to-Do List App")
root.geometry("400x500")
root.configure(bg="#e3f2fd")

# functions
def add_task():
	task = task_entry.get()
	if task.strip():
		task_listbox.insert(tk.END, task)
		task_entry.delete(0, tk.END)
	else:
		messagebox.showerror("Error", "Task cannot be empty.")

def delete_task():
	selected = task_listbox.curselection()
	if selected:
		task_listbox.delete(selected[0])
	else:
		messagebox.showerror("Error", "Selected a task to delete.")

def clear_task():
	task_listbox.delete(0, tk.END)

# Title Label
title_label = tk.Label(root, text="To-Do list", font=("Arial", 24), bg="#e3f2fd")
title_label.pack(pady=10)

task_entry = tk.Entry(root, font=("Arial", 24), width=30)
task_entry.pack(pady=10)

# marco para botones
button_frame = tk.Frame(root, bg="#e3f2fd")
button_frame.pack(pady=10)

#botones
add_button = tk.Button(button_frame, text="Add task", command=add_task, font=("Arial", 12), bg="#4caf50", fg="white")
add_button.grid(row=0, column=0, padx=5)

delete_button = tk.Button(button_frame, text="Delete task", command=delete_task, font=("Arial", 12), bg="#4caf50", fg="white")
delete_button.grid(row=0, column=1, padx=5)

clear_button = tk.Button(button_frame, text="Clear task", command=clear_task, font=("Arial", 12), bg="#4caf50", fg="white")
clear_button.grid(row=0, column=2, padx=5)

#task listbox with scrollbar
frame = tk.Frame(root)
frame.pack(pady=10)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

task_listbox = tk.Listbox(frame, width=50, height=15, yscrollcommand=scrollbar.set, font=("Arial", 12))
task_listbox.pack(pady=10)

scrollbar.config(command=task_listbox.yview)

# exit button
exit_button = tk.Button(root, text="Exit", command=root.destroy, font=("Arial", 12), bg="#d32f2f", fg="white")
exit_button.pack(pady=10)

root.mainloop()