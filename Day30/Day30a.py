import tkinter as tk

#Main Window
root = tk.Tk()
root.title("Basic Button Example")
root.geometry("300x200")

#Button Click Handler
def on_click().
	print("Button clicked")

#create Button
button = tk.Button(root, text="Click Me", command=on_click)
button.pack()

#Run the application
root.mainloop()

