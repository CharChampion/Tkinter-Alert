import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.geometry("400x400")
window.title("Tkinter Alert")

def display():
    messagebox.showwarning("Virus detected")

b = tk.Button(window, text = "Scan for virus", command = display)
b.pack()

window.mainloop()