import tkinter as tk
import re

def check_strength():
    password = entry.get()
    strength = ""

    length = len(password) >= 8
    upper = re.search(r"[A-Z]", password)
    digit = re.search(r"\d", password)
    special = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)

    score = sum([length, bool(upper), bool(digit), bool(special)])

    if score == 4:
        strength = "Strong 💪"
    elif score == 3:
        strength = "Medium 🙂"
    else:
        strength = "Weak ⚠️"

    result_label.config(text=f"Strength: {strength}")

# Create window
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("320x200")

# Title
tk.Label(root, text="Password Checker", font=("Arial", 16)).pack(pady=10)

# Entry
tk.Label(root, text="Enter Password:").pack()
entry = tk.Entry(root, show="*")
entry.pack(pady=5)

# Button
tk.Button(root, text="Check Strength", command=check_strength).pack(pady=10)

# Result
result_label = tk.Label(root, text="")
result_label.pack()

# Run app
root.mainloop()