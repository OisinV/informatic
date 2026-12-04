import tkinter as tk

root = tk.Tk()
root.title("Graduation from tutorial to reading docs!")
root.geometry("1080x1080")
root.config(bg="Black")

label = tk.Label(root, text="I am gonna go insane aren't I?", font=("Arial", 50), fg="Purple", bg="Black")
label.pack()

root.mainloop()