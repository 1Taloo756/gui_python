import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.title("Examples")
window.geometry("500x300")


def check_login():
    username = entry_user.get()
    passward = entry_pass.get()
    if username == "admin" and passward == "1234":
        messagebox.showinfo("Success", "Login Successful!")
    else:
        messagebox.showinfo("Error", "Invalid Username or Password")


tk.Label(window, text="Username").pack()
entry_user = tk.Entry(window)
entry_user.pack()


tk.Label(window, text="Password").pack()
entry_pass = tk.Entry(window)
entry_pass.pack()

tk.Button(window, command=check_login, text="Login").pack(pady=10)
window.mainloop()
