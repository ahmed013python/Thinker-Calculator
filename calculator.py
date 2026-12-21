import tkinter as tk

root = tk.Tk()
root.title("Calculator")

# Define the entry before the callbacks access it.
entry = tk.Entry(root, width=24, borderwidth=5, font=("Arial", 18), justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)


def button_click(item):
    entry.insert(tk.END, str(item))


def button_clear():
    entry.delete(0, tk.END)


def button_equal():
    try:
        result = eval(entry.get(), {"__builtins__": None}, {})
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except (SyntaxError, TypeError, ZeroDivisionError, NameError):
        entry.delete(0, tk.END)
        entry.insert(0, "Error")


buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("+", 4, 2), ("=", 4, 3),
]

for label, row, column in buttons:
    command = button_equal if label == "=" else lambda value=label: button_click(value)
    tk.Button(root, text=label, width=5, height=2, command=command).grid(
        row=row, column=column, padx=2, pady=2
    )

tk.Button(root, text="Clear", width=23, height=2, command=button_clear).grid(
    row=5, column=0, columnspan=4, padx=2, pady=2
)

root.mainloop()