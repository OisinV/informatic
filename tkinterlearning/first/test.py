import tkinter as tk
import tkinter.ttk as ttk
import time
import sys

window = tk.Tk()

window.title('Hans')
window.geometry("480x580")

count = 0

def panzerhalt():
    global count
    count += 1

    labulsz.config(text="screech")
    labelcount.config(text=f"Times pressed: {count}")
    
    window.after(5000, lambda: labulsz.config(text=""))

labuls = tk.Label(
    window,
    text="Sum text or sumting much",
    font=("Arial", 24),
    fg="black",
    bg="purple",
    padx=20,
    pady=20)
labuls.pack()

labulz = tk.Label(
    window,
    text="Some text or something much",
    font=("Arial", 12),
    fg="black",
    bg="purple",
    padx=20,
    pady=20)
labulz.pack()

labulsz = tk.Label(window)
labulsz.pack()

buttun = tk.Button(window, text="textus",
                   command=panzerhalt)
buttun.pack()

labelcount = tk.Label(window, text=f"Times pressed: {count}")
labelcount.pack()

botttun = tk.Button(window,
                    text="Quitus",
                    font=("Arial", 24),
                    command=window.destroy)
botttun.pack()

window.mainloop()