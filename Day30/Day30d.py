import tkinter as tk

# Main Window
root = tk.Tk()
root.title("Button State Management")
root.geometry("300x200")

def toggle_state():
    # Comprueba el estado actual del primer botón
    if button['state'] == 'normal':
        button.config(state='disabled')
        btn_toggle.config(text="Enable Button") # Actualiza el texto del segundo botón
    else:
        button.config(state='normal')
        btn_toggle.config(text="Disable Button") # Actualiza el texto del segundo botón

# Botón 1 (El que cambia de estado)
button = tk.Button(root, text="I am active")
button.pack(pady=10)

# Botón 2 (El que ejecuta la acción) - Nombre de variable cambiado a btn_toggle
btn_toggle = tk.Button(root, text="Disable Button", command=toggle_state)
btn_toggle.pack(pady=10)

# Run the application
root.mainloop()