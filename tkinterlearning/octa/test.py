import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.geometry("480x480")
root.title("Get ze new buttons!")

menubar = tk.Menu(root)

root.config(bg="white", menu=menubar)

name = None

def Show(event):
    TempText = ""
    combotext = combobox.get()

    if nameofuser == "Micheal":
        TempText = "GAY FEMBOY ALERT!!!"
    elif nameofuser == "Xander":
        TempText = "Hope you still alive!"
    elif combotext == "Skittles":
        TempText = "I always knew you were gay, you fruity :)"
    elif combotext == "Strawberry":
        TempText = "Überfruit ja? Verstehst du?"
    elif combotext == "Durian":
        TempText = "Little stinky, but never had it, so I can't judge."
    
    label1.config(text=TempText)

namewin = None
nameofuser = None

def Name():
    global namewin

    def _Actrion(event):
        global nameofuser

        nameofuser = comboname.get()

        namewin.destroy()

    if namewin != None and namewin.winfo_exists():
        namewin.destroy()
        return

    namewin = tk.Toplevel(root)
    namewin.geometry("200x200")
    namewin.title("Hallos")

    recNames = ['Empty', 'Sebestiaan', 'Micheal', 'Xander', 'Mitchel', 'Oisin']

    comboname = ttk.Combobox(namewin, values=recNames)
    comboname.pack(pady=10)
    comboname.set("Empty")

    comboname.bind("<<ComboboxSelected>>", _Actrion)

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

optionmenu = tk.Menu(menubar, tearoff=0)
optionmenu.add_command(label="Select Name",
                       command=Name)
optionmenu.add_separator()
optionmenu.add_command(label="Useless Button")

menubar.add_cascade(label="Options",
                    menu=optionmenu)

root.mainloop()