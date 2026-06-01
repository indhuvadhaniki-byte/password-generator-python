import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    try:
        length = int(length_entry.get())

        characters = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(characters) for _ in range(length))

        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)

        if length < 8:
            strength_label.config(text="Strength: Weak")
        elif length < 12:
            strength_label.config(text="Strength: Medium")
        else:
            strength_label.config(text="Strength: Strong")

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")

def copy_password():
    password = password_entry.get()

    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")
    else:
        messagebox.showwarning("Warning", "Generate a password first!")

# Main Window
root = tk.Tk()
root.title("Password Generator")
root.geometry("450x300")

# Title
title = tk.Label(root, text="Password Generator", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Length Input
length_label = tk.Label(root, text="Enter Password Length:")
length_label.pack()

length_entry = tk.Entry(root)
length_entry.pack(pady=5)

# Generate Button
generate_btn = tk.Button(root, text="Generate Password", command=generate_password)
generate_btn.pack(pady=10)

# Password Display
password_entry = tk.Entry(root, width=40)
password_entry.pack(pady=10)

# Copy Button
copy_btn = tk.Button(root, text="Copy Password", command=copy_password)
copy_btn.pack(pady=5)

# Strength Label
strength_label = tk.Label(root, text="Strength: ")
strength_label.pack(pady=10)

root.mainloop()