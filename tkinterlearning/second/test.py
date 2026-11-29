import tkinter as tk

root = tk.Tk()
root.geometry("360x240")

def Hallos():
    getTW = typewindow.get()
    print(f"Hello {getTW}")
    typewindow.delete(0, tk.END)

typewindow = tk.Entry(root)
typewindow.pack()

button = tk.Button(root, text="Activate", command=Hallos)
button.pack()

root.mainloop()