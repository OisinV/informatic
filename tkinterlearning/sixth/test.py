import tkinter as tk

root = tk.Tk()
root.title("HANS, GET ZE DRAWING PANZER")
root.geometry("480x480")
root.config(bg="black")

canvas = tk.Canvas(root, bg="black",
                   width=380, height=380)
canvas.pack(pady=5)

canvas.create_rectangle(20, 20, 360, 360, fill='purple', outline="purple")

canvas.create_oval(50, 50, 270, 300, fill='magenta', outline="magenta")

canvas.create_line(20, 20, 360, 360, fill='white')

canvas.create_text(380//2, 380//2, text="Hallos!",
                   font=("Arial", 24))

root.mainloop()