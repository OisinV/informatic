import tkinter as tk

root = tk.Tk()
root.title("Login Grabber")
root.geometry("480x480")

def LoginGrabber(event):
    Username = entry1.get()
    Password = entry2.get()

    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)

    print(f"""Username: {Username}
Password: {Password}""")

    label3.config(text="Form send")
    root.after(5000, lambda: label3.config(text="Form not send"))

form = tk.Frame(root)
form.pack(pady=20)

label1 = tk.Label(form, text="Username")
label1.grid(row=0, column=0)
entry1 = tk.Entry(form)
entry1.grid(row=0, column=1)

label2 = tk.Label(form, text="Password")
label2.grid(row=1, column=0)
entry2 = tk.Entry(form)
entry2.grid(row=1, column=1)

button = tk.Button(root, text="Send Form")
button.pack()
root.bind("<Return>", LoginGrabber)

label3 = tk.Label(root, text="Form not send")
label3.pack()

root.mainloop()