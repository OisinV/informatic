import tkinter as tk
import tkinter.messagebox as tkmb

root = tk.Tk()
root.geometry("480x480")
root.title("Panzer")

fruity = ["Apple", "Durian", "Orange", "Banana", "Mango", "Strawberry", "Skittles"]

def Show():
    sel = listbox.curselection()
    if sel:
        choice = listbox.get(sel[0])

        if choice == "Strawberry":
            label.config(text="The best fruit: Strawberry")
            return

        if choice == "Skittles":
            label.config(text="I always knew you were gay, you fruity :)")
            return
        
        label.config(text=choice)

def Deletus():
    sel = listbox.curselection()
    if sel:
        listbox.delete(sel[0])

listbox = tk.Listbox(root)
listbox.pack()
for x in fruity:
    listbox.insert(tk.END, x)

button = tk.Button(root, text="Show", command=Show)
button.pack()

buttonDel = tk.Button(root, text="Deletus Begonus", command=Deletus)
buttonDel.pack()

label = tk.Label(root)
label.pack()

root.mainloop()