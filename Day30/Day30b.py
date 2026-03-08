import tkinter as tk

#Main Window
root = tk.Tk()
root.title("Button Events")
root.geometry("300x200")

#Event Handlers
def on_enter(event):
	button.config(text="Mouse Over")

def on_leave(event):
	button.config(text="Mouse Out")

#create Button
button = tk.Button(root, text="Hover Me")
button.pack(pady=20)

#Bind events
button.bind("<Enter>", on_enter)
button.bind("<Leave>", on_leave)

#Run the application
root.mainloop()