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

def Count():
    content = textbox.get("1.0", tk.END)
    words = len(content.split())
    CountLabel.config(text=f"Counted words: {words}")

def TextboxDel():
    textbox.delete("1.0", tk.END)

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

textbox = tk.Text(root, width=30,
               height=5)
textbox.pack()

textbox.insert("1.0", "L1\nL2")

CountButton = tk.Button(root, text="Count", command=Count)
CountButton.pack()

CountDeleteButton = tk.Button(root, text="Delete", command=TextboxDel)
CountDeleteButton.pack()

CountLabel = tk.Label(root)
CountLabel.pack()

root.mainloop()

#L1
#L2
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#HANS, GET ZE FLAMMENWERFER!
#FORGET ZAT HANS, GET ZE FLAMMENPANZER!
#
#FLAMMENWERFER, GET ZE HANS!
#FORGET ZAT FLAMMENPANZER, GET ZE HANS!