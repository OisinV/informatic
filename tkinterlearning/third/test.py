import tkinter as tk

root = tk.Tk()
root.title("Login Grabber")
root.geometry("480x480")

def LoginGrabber(event):
    if SoulAgree.get():
        Username = entry1.get()
        Password = entry2.get()

        if Username == "" or Password == "":
            label3.config(text="Cannot send an empty form!")
            root.after(5000, lambda: label3.config(text="Form not send"))
            return

        entry1.delete(0, tk.END)
        entry2.delete(0, tk.END)

        print(f"""CONTENT FORM:
    Username: {Username}
    Password: {Password}
    And recieved empty pringles can!""")

        label3.config(text="Form send")
        root.after(5000, lambda: label3.config(text="Form not send"))
    else:
        label3.config(text="Need to agree to soul being sold!")
        root.after(5000, lambda: label3.config(text="Form not send"))

form = tk.Frame(root, pady=20)
form.pack()

label1 = tk.Label(form, text="Username")
label1.grid(row=0, column=0)
entry1 = tk.Entry(form)
entry1.grid(row=0, column=1)

label2 = tk.Label(form, text="Password")
label2.grid(row=1, column=0)
entry2 = tk.Entry(form)
entry2.grid(row=1, column=1)

SoulAgree = tk.BooleanVar()
Check = tk.Checkbutton(root, text="I agree to my soul being sold to the developer of this code.", variable=SoulAgree)
Check.pack()

button = tk.Button(root, text="Send Form", command=lambda: LoginGrabber(None))
button.pack()
root.bind("<Return>", LoginGrabber)

label3 = tk.Label(root, text="Form not send")
label3.pack()

root.mainloop()