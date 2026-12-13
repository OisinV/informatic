import tkinter as tk

_stdwidth = 1920
_stdlength = 1080

root = tk.Tk()
root.title("Panzer")
root.geometry(f"{_stdwidth}x{_stdlength}")


def scaled(event):
    Xpc = event.width / _stdwidth
    Ypc = event.length / _stdlength

    scale = min(Xpc, Ypc)

root.bind("<Configure>", scaled)
root.mainloop()