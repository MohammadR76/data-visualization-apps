import tkinter as tk
from tkinter import messagebox


def calculate():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        operation = operation_var.get()

        if operation == "add":
            result = num1 + num2
        elif operation == "sub":
            result = num1 - num2
        elif operation == "mul":
            result = num1 * num2
        elif operation == "div":
            if num2 == 0:
                messagebox.showerror("Error", "Cannot divide by zero")
                return
            result = num1 / num2
        else:
            messagebox.showerror("Error", "Invalid operation")
            return

        result_label.config(text=f"Result: {result}")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")


root = tk.Tk()
root.title("Calculater")
root.geometry("300x400")

tk.Label(root, text="First Number").pack()
entry_num1 = tk.Entry(root)
entry_num1.pack()

tk.Label(root, text="Second Number").pack()
entry_num2 = tk.Entry(root)
entry_num2.pack()

operation_var = tk.StringVar(value="add")

tk.Radiobutton(root, text="Add", variable=operation_var, value="add").pack()
tk.Radiobutton(root, text="Subtract", variable=operation_var,
               value="sub").pack()
tk.Radiobutton(root, text="Multiply", variable=operation_var,
               value="mul").pack()
tk.Radiobutton(root, text="Divide", variable=operation_var, value="div").pack()

tk.Button(root, text="Calculate!", command=calculate).pack(pady=10)
result_label = tk.Label(root, text="Result:")
result_label.pack()
root.mainloop()
