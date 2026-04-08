# This is my calculator for the assignment
import tkinter as tk

# Create main window for the calculator
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.resizable(False, False)

# Entry field (display screen)
entry = tk.Entry(root, width=16, font=('Arial', 24), borderwidth=2, relief="ridge", justify='right')
entry.grid(row=0, column=0, columnspan=4, pady=10)

# Function to handle button clicks
def click_button(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(value))

# Function to clear screen
def clear():
    entry.delete(0, tk.END)

# Function to evaluate expression
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Button layout
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
]

# Create buttons dynamically
for (text, row, col) in buttons:
    if text == '=':
        button = tk.Button(root, text=text, width=5, height=2, font=('Arial', 14),
                           command=calculate)
    else:
        button = tk.Button(root, text=text, width=5, height=2, font=('Arial', 14),
                           command=lambda t=text: click_button(t))

    button.grid(row=row, column=col, padx=5, pady=5)

# Clear button
clear_btn = tk.Button(root, text='C', width=22, height=2, font=('Arial', 14), command=clear)
clear_btn.grid(row=5, column=0, columnspan=4, pady=10)

# Run app
root.mainloop()