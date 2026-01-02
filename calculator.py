import tkinter as tk

first_num = None
operation = None

def button_click(text):
    global first_num, operation
    
    current = display.get()
    
    if text.isdigit():
        # Clear initial "0" or "Error" when starting to type
        if current == "0" or current == "Error":
            display.delete(0, tk.END)
            history_label.config(text="")
        
        display.insert(tk.END, text)
    
    elif text == 'C':
        display.delete(0, tk.END)
        display.insert(0, "0")
        history_label.config(text="")
        first_num = None
        operation = None
    
    elif text == '±':
        if current.startswith('-'):
            display.delete(0)
            display.insert(0, current[1:])
        elif current != "0":
            display.delete(0, tk.END)
            display.insert(0, '-' + current)
    
    elif text in ['+', '−', '×', '÷']:
        try:
            first_num = int(display.get())
            operation = text
            history_label.config(text=f"{first_num} {operation} ")
            display.delete(0, tk.END)
            display.insert(0, "0")
        except ValueError:
            display.delete(0, tk.END)
            display.insert(0, "Error")
            history_label.config(text="")
    
    elif text == '=':
        if first_num is not None and operation is not None:
            try:
                second_num = int(display.get())
                
                if operation == '+':
                    result = first_num + second_num
                elif operation == '−':
                    result = first_num - second_num
                elif operation == '×':
                    result = first_num * second_num
                elif operation == '÷':
                    if second_num == 0:
                        raise ZeroDivisionError
                    if first_num % second_num != 0:
                        raise ValueError("Non-integer result")
                    result = first_num // second_num
                
                # Update history to show full expression with =
                history_label.config(text=f"{first_num} {operation} {second_num} =")
                
                # Show integer result in main display
                display.delete(0, tk.END)
                display.insert(0, str(result))
                
                # Reset for next operation
                first_num = None
                operation = None
                
            except ZeroDivisionError:
                display.delete(0, tk.END)
                display.insert(0, "Error")
                history_label.config(text="Error")
            except ValueError:
                display.delete(0, tk.END)
                display.insert(0, "Error")
                history_label.config(text="Error")

# Main window setup
root = tk.Tk()
root.title("Calculator")
root.configure(bg="#121212")
root.resizable(False, False)

# Title "Calculator" at the very top
title_label = tk.Label(
    root,
    text="Calculator",
    font=("Helvetica", 20, "bold"),
    bg="#121212",
    fg="#ffffff",
    pady=15
)
title_label.grid(row=0, column=0, columnspan=4)

# History label (shows expression like "7 + 5 =")
history_label = tk.Label(
    root,
    text="",
    font=("Helvetica", 24),
    bg="#121212",
    fg="#bbbbbb",
    anchor="e",
    padx=30
)
history_label.grid(row=1, column=0, columnspan=4, sticky="ew", pady=(0, 10))

# Main display (big green integer result)
display = tk.Entry(
    root,
    font=("Helvetica", 48, "bold"),
    bg="#1e1e1e",
    fg="#00ff00",  # Bright green like in the image
    justify="right",
    bd=0,
    relief="flat"
)
display.grid(row=2, column=0, columnspan=4, padx=20, pady=(0, 30), ipady=20, sticky="ew")
display.insert(0, "0")

# Remove decimal point button since we only want integers
# Button styles
button_config = {
    "font": ("Helvetica", 24),
    "bg": "#333333",
    "fg": "white",
    "activebackground": "#555555",
    "bd": 0,
    "relief": "flat",
    "width": 5,
    "height": 2
}

operator_config = button_config.copy()
operator_config.update({"bg": "#ff9500", "activebackground": "#ffb84d"})

special_config = button_config.copy()
special_config.update({"bg": "#a6a6a6", "fg": "black", "activebackground": "#cccccc"})

# Buttons layout (removed '.' button)
buttons = [
    ('C', 3, 0, special_config), ('±', 3, 1, special_config), ('%', 3, 2, special_config), ('÷', 3, 3, operator_config),
    ('7', 4, 0, button_config), ('8', 4, 1, button_config), ('9', 4, 2, button_config), ('×', 4, 3, operator_config),
    ('4', 5, 0, button_config), ('5', 5, 1, button_config), ('6', 5, 2, button_config), ('−', 5, 3, operator_config),
    ('1', 6, 0, button_config), ('2', 6, 1, button_config), ('3', 6, 2, button_config), ('+', 6, 3, operator_config),
    ('0', 7, 0, button_config, 3), ('=', 7, 3, operator_config)  # 0 spans 3 columns, no decimal button
]

for btn in buttons:
    text = btn[0]
    row = btn[1]
    col = btn[2]
    config = btn[3]
    colspan = btn[4] if len(btn) > 4 else 1
    
    if text == '0':
        config = config.copy()
        config["width"] = 15  # Wider to fill the space where . was
    
    button = tk.Button(root, text=text, **config, command=lambda t=text: button_click(t))
    button.grid(row=row, column=col, columnspan=colspan, padx=10, pady=10, sticky="nsew")

# Grid configuration
for i in range(4):
    root.grid_columnconfigure(i, weight=1)

for i in range(3, 8):
    root.grid_rowconfigure(i, weight=1)

root.mainloop()