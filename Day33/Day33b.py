from tkinter import messagebox

root = tk.Tk()
root.withdraw() # oculta la ventana principal

messagebox.showinfo("Title", "This is an information mesage")
messagebox.showwarning("Title", "Advertencia")
messagebox.showerror("Title", "Error")

response = messagebox.askyesno("Question", "Do you want to continue?")
print("Response: ", response)