import tkinter as tk

window = tk.Tk()
window.title("Examples")
window.geometry("500x300")

button1 = tk.Button(window, text="Button 1", width=10)
button2 = tk.Button(window, text="Button 2", width=10)
button3 = tk.Button(window, text="Button 3", width=10)
# PACK()
# button3 = tk.Button(window, text="Button 3", width=24)
# button1.pack(pady=30)
# button2.pack(pady=30)
# button3.pack(pady=30)

# GRID()
# button1.grid(row=0, column=0, padx=10, pady=20)
# button2.grid(row=0, column=1, padx=10, pady=20)
# button3.grid(row=1, column=0, columnspan=2, padx=10, pady=20)

# window.grid_columnconfigure(0, weight=1)
# window.grid_columnconfigure(1, weight=1)

# Place()
button1.place(x=30, y=40)
button2.place(x=170, y=85)
button3.place(x=30, y=140)


window.mainloop()
