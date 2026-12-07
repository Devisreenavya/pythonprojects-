
import tkinter as tk
import math

# Main window
root = tk.Tk()
root.title("Team 1 Calculator")
root.geometry("360x550")
root.configure(bg="#1e293b")
root.resizable(False, False)

# Display
display = tk.Entry(
    root,
    font=("Arial", 25),
    justify="right",
    bg="white",
    fg="black",
    bd=8
)
display.grid(row=0, column=0, columnspan=4,
             padx=12, pady=15, ipady=15, sticky="ew")

# Functions
def press(value):
    display.insert(tk.END, value)

def clear():
    display.delete(0, tk.END)

def delete():
    value = display.get()
    clear()
    display.insert(0, value[:-1])

def calculate():
    try:
        expression = display.get()

        allowed = set("0123456789+-*/%.() ")
        if not expression or not all(c in allowed for c in expression):
            raise ValueError()

        result = eval(expression, {"__builtins__": {}}, {})

        if isinstance(result, complex) or not math.isfinite(result):
            raise ValueError()

        result = round(result, 10)

        clear()
        display.insert(0, str(result))

        history_box.insert(
            tk.END,
            f"{expression} = {result}"
        )

    except Exception:
        clear()
        display.insert(0, "Error")

def percentage():
    try:
        result = float(display.get()) / 100
        clear()
        display.insert(0, str(result))
    except Exception:
        clear()
        display.insert(0, "Error")

def clear_history():
    history_box.delete(0, tk.END)

# Button design
def create_button(text, row, col, command, color="#334155"):
    tk.Button(
        root,
        text=text,
        font=("Arial", 16, "bold"),
        bg=color,
        fg="white",
        width=6,
        height=2,
        command=command
    ).grid(row=row, column=col, padx=4, pady=4)

# Calculator buttons
buttons = [
    ("AC", 1, 0, clear),
    ("DEL", 1, 1, delete),
    ("%", 1, 2, percentage),
    ("÷", 1, 3, lambda: press("/")),

    ("7", 2, 0, lambda: press("7")),
    ("8", 2, 1, lambda: press("8")),
    ("9", 2, 2, lambda: press("9")),
    ("×", 2, 3, lambda: press("*")),

    ("4", 3, 0, lambda: press("4")),
    ("5", 3, 1, lambda: press("5")),
    ("6", 3, 2, lambda: press("6")),
    ("−", 3, 3, lambda: press("-")),

    ("1", 4, 0, lambda: press("1")),
    ("2", 4, 1, lambda: press("2")),
    ("3", 4, 2, lambda: press("3")),
    ("+", 4, 3, lambda: press("+")),

    ("0", 5, 0, lambda: press("0")),
    (".", 5, 1, lambda: press(".")),
    ("(", 5, 2, lambda: press("(")),
    (")", 5, 3, lambda: press(")"))
]

for text, row, col, command in buttons:
    color = "#f59e0b" if text in ["+", "−", "×", "÷"] else "#334155"
    create_button(text, row, col, command, color)

# Equal button
tk.Button(
    root,
    text="=",
    font=("Arial", 18, "bold"),
    bg="#16a34a",
    fg="white",
    command=calculate
).grid(row=6, column=0, columnspan=4,
       padx=5, pady=8, sticky="ew")

# History heading
tk.Label(
    root,
    text="Calculation History",
    font=("Arial", 13, "bold"),
    bg="#1e293b",
    fg="white"
).grid(row=7, column=0, columnspan=4, pady=5)

# History list
history_box = tk.Listbox(
    root,
    height=5,
    font=("Arial", 10)
)
history_box.grid(row=8, column=0, columnspan=4,
                 padx=10, pady=5, sticky="ew")

# Clear history
tk.Button(
    root,
    text="Clear History",
    bg="#dc2626",
    fg="white",
    command=clear_history
).grid(row=9, column=0, columnspan=4, pady=8)

root.mainloop()
