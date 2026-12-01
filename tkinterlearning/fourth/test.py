import tkinter as tk
import tkinter.messagebox as tkmb

root = tk.Tk()
root.title("THIEF")
root.geometry("480x480")

def Result():
    Option = OptionStr.get()
    Situation = "Nothing"

    if Option == "Default":
        tkmb.showinfo("Default", "Select another option other than the default option!")
        return

    elif Option == "6": # the contradicting hidden option :))))
        Situation = "The best number for sharing among 3 people! ദി(˵ •̀ ᴗ - ˵ ) ✧"

    else:
        Situation = f"You selected {Option}! (ain't gonna write custom text)"

    label2.config(text=Situation)
    listbox.insert(tk.END, Situation)
    root.after(5000, lambda: label2.config(text="Nothing"))
    return

label1 = tk.Label(root, text="Select 1, 2, 3 or 4 to continue.")
label1.pack()

OptionStr = tk.StringVar(value="Default")

for name in ['Default', '1', '2', '3', '4']:
    rb = tk.Radiobutton(root, text=name,
                        variable=OptionStr,
                        value=name)
    rb.pack(anchor="w", padx=20)

button = tk.Button(root, text="Show Result",
                   command=Result)
button.pack()

label2 = tk.Label(root, text="Nothing")
label2.pack()

listbox = tk.Listbox(root)
listbox.pack()

root.mainloop()