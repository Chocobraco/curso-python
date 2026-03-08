import tkinter as tk

root = tk.Tk()
root.title("Clear Canvas")
root.geometry("400x400")

# CREATE CANVAS
canvas = tk.Canvas(root, width=400, height=300, bg="white")
canvas.pack()

# draw on mouse drag
def draw(event):
	x, y = event.x, event.y
	canvas.create_oval(x, y, x+20, y+20, fill="red", outline="black")

def clear_canvas():
	canvas.delete("all")

# rastrear movimiento del ratón:
canvas.bind("<B1-Motion>", draw)

# clear button
clear_btn = tk.Button(root, text="Clear", command=clear_canvas)
clear_btn.pack(pady=10)

root.mainloop()