import tkinter as tk

root = tk.Tk()
root.title("Panzer, get ze drawing machine gewehr!")
root.geometry("480x480")
root.config(bg="black")

last = None
def draw_dottus(event):
    global last
    x, y = event.x, event.y
    last = canvas.create_oval(x-4, y-4, x+4, y+4,
                       fill="purple",
                       outline="purple")

def move_it(event):
    global last
    if last == None: return
    dx, dy = 0, 0
    print(str(event))
    if event.keysym == "Right": dx = 10
    elif event.keysym == "Left": dx = -10
    elif event.keysym == "Down": dy = 10
    elif event.keysym == "Up": dy = -10
    canvas.move(last, dx, dy)

canvas = tk.Canvas(root, bg="white",
                   width=480, height=480)
canvas.pack()
canvas.bind("<B1-Motion>", draw_dottus, add='+')
canvas.bind("<Button-1>", lambda event: canvas.focus_set(), add='+')

ArrowKeys = ["<Right>", "<Left>", "<Down>", "<Up>"]
for key in ArrowKeys:
    canvas.bind(key, move_it, add='+')

root.mainloop()