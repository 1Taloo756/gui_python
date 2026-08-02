import tkinter as tk

window = tk.Tk()
window.title("Thinker Frames Example")
window.geometry("500x300")


top_frame = tk.Frame(window, bg="lightblue", height=100)
top_frame.pack(fill="x")


bottom_frame = tk.Frame(window, bg="lightgreen", height=200)
bottom_frame.pack(fill="both", expand=True)


label_top = tk.Label(top_frame, text="Top frame", bg="lightblue")
label_top.pack(pady=20)


label_bottom = tk.Label(bottom_frame, text="Bottom frame", bg="lightgreen")
label_bottom.pack(pady=50)

window.mainloop()
