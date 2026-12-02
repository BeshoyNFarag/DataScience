import tkinter as tk

root = tk.Tk()
root.title("My first Python window")
root.geometry("400x200")

label = tk.Label(
    root,
    text="HELLO! Your Python GUI is working!",
    font=("Arial", 14)
)
label.pack(pady=60)

root.mainloop()