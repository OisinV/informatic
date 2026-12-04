import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.geometry("480x480")
root.title("Get ze new buttons!")
root.config(bg="white")

def Show(event):
    TempText = ""
    combotext = combobox.get()

    if combotext == "Skittles":
        TempText = "I always knew you were gay, you fruity :)"
    elif combotext == "Strawberry":
        TempText = "Überfruit ja? Verstehst du?"
    elif combotext == "Durian":
        TempText = "Little stinky, but never had it, so I can't judge."
    
    label1.config(text=TempText)

button1 = tk.Button(root, text="Eald")
button1.pack(pady=10)

button2 = ttk.Button(root, text="New")
button2.pack()

options = ['Strawberry', 'Durian', 'Skittles']

combobox = ttk.Combobox(root, values=options,
                        state="readonly")
combobox.pack(pady=10)
combobox.set("Skittles")

combobox.bind("<<ComboboxSelected>>", Show)

label1 = ttk.Label(root, text="Hadth been yet to selected")
label1.pack()

root.mainloop()