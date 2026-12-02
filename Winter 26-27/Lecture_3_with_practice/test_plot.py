print("HELLO - THIS FILE IS RUNNING", flush=True)

import tkinter as tk

root = tk.Tk()
root.title("TEST WINDOW")
root.geometry("500x300")

label = tk.Label(root, text="HELLO FROM PYTHON!")
label.pack(pady=100)

print("WINDOW IS OPENING", flush=True)

root.mainloop()

print("WINDOW CLOSED", flush=True)