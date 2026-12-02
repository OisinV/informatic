import tkinter as tk

root = tk.Tk()
root.title("Panzer, get ze drawing machine gewehr!")
root.geometry("480x480")
root.config(bg="black")

old_x, old_y = None, None
def draw_dottus(event):
    global old_x, old_y
    x, y = event.x, event.y
    if x != old_x or y != old_y:
        canvas.create_oval(x-4, y-4, x+4, y+4,
                           fill="purple",
                           outline="purple")
        old_x, old_y = x, y

canvas = tk.Canvas(root, bg="white",
                   width=480, height=480)
canvas.pack()
canvas.bind("<B1-Motion>", draw_dottus)

root.mainloop()