from tkinter import messagebox

# mensajes INFORMATIVOS
messagebox.showinfo("Title", "This is an information mesage")

# mensajes ADVERTENCIAS
messagebox.showwarning("Title", "Advertencia")

# mensajes ERROR
messagebox.showerror("Title", "Error")

# mensajes de preguntas
messagebox.askquestion("Title", "¿quieres... ?")

# devuelve True o False en forma de aceptar/cancelar
messagebox.askokcancel("Title", "¿Deseas continuar con la operación?") 

# devuelve True o False en forma de si/no
messagebox.askyesno("Title", "¿Estás seguro de querer eliminar esto?")

# devuelve True, False o None
messagebox.askyesnocancel("Title", "¿Quieres guardar los cambios antes de salir?")

# devuelve True o False
messagebox.askretrycancel("Title", "No se pudo conectar al servidor. ¿Reintentar?")