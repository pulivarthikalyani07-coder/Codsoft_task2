import tkinter as tk
from tkinter import messagebox


def calculate(operation):
    try:
        num1 = float(first_entry.get())
        num2 = float(second_entry.get())

        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            if num2 == 0:
                messagebox.showerror("Error", "Cannot divide by zero")
                return
            result = num1 / num2

        result_label.config(text=f"Result: {result}")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")


# Main Window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("400x350")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="Simple Calculator",
    font=("Arial", 20, "bold")
)
title.pack(pady=20)

# First Number
first_label = tk.Label(
    root,
    text="Enter First Number:",
    font=("Arial", 12)
)
first_label.pack()

first_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=20
)
first_entry.pack(pady=5)

# Second Number
second_label = tk.Label(
    root,
    text="Enter Second Number:",
    font=("Arial", 12)
)
second_label.pack()

second_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=20
)
second_entry.pack(pady=5)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=20)

add_btn = tk.Button(
    button_frame,
    text="+",
    font=("Arial", 14, "bold"),
    width=5,
    command=lambda: calculate("+")
)
add_btn.grid(row=0, column=0, padx=5)

sub_btn = tk.Button(
    button_frame,
    text="-",
    font=("Arial", 14, "bold"),
    width=5,
    command=lambda: calculate("-")
)
sub_btn.grid(row=0, column=1, padx=5)

mul_btn = tk.Button(
    button_frame,
    text="×",
    font=("Arial", 14, "bold"),
    width=5,
    command=lambda: calculate("*")
)
mul_btn.grid(row=0, column=2, padx=5)

div_btn = tk.Button(
    button_frame,
    text="÷",
    font=("Arial", 14, "bold"),
    width=5,
    command=lambda: calculate("/")
)
div_btn.grid(row=0, column=3, padx=5)

# Result
result_label = tk.Label(
    root,
    text="Result:",
    font=("Arial", 14, "bold"),
    fg="blue"
)
result_label.pack(pady=10)

# Run Application
root.mainloop()