import tkinter as tk
from tkinter import ttk
from math import *
from datetime import datetime
import re

# Custom math functions
def sec_func(n): return 1 / cos(radians(n))
def cosec_func(n): return 1 / sin(radians(n))
def cot_func(n): return 1 / tan(radians(n))
def acot_func(n): return degrees(atan(1 / n))
def asec_func(n): return degrees(acos(1 / n))
def acosec_func(n): return degrees(asin(1 / n))
def fact_func(n): 
    if n < 0 or n != int(n):
        raise ValueError("Factorial requires non-negative integer")
    return 1 if n == 0 else n * fact_func(n - 1)
def sumation_func(n): return sum(range(int(n) + 1))

# Modern color palette with gradients
bg_color = "#0f0f23"
fg_color = "#e0e0ff"
btn_bg = "#1a1a3e"
btn_fg = "#ffffff"
btn_hover = "#2d2d5e"
btn_active = "#3d3d7e"
operator_bg = "#2d1b69"
operator_hover = "#3d2b79"
equal_bg = "#6c5ce7"
equal_hover = "#7c6cf7"
equal_active = "#5c4cd7"
input_bg = "#1a1a3e"
input_fg = "#ffffff"
accent_color = "#a29bfe"
error_color = "#ff6b6b"
success_color = "#51cf66"

# GUI setup
root = tk.Tk()
root.title("Modern Scientific Calculator")
root.geometry("450x700")
root.resizable(False, False)
root.configure(bg=bg_color)

# Add icon-like symbol
root.iconbitmap(default='')

# Custom font styles
title_font = ("Segoe UI", 24, "bold")
display_font = ("Segoe UI Light", 20)
result_font = ("Segoe UI", 14)
button_font = ("Segoe UI", 14)
small_font = ("Segoe UI", 10)

# Mode variable
mode_var = tk.StringVar(value="simple")

# Top frame for mode and title
top_frame = tk.Frame(root, bg=bg_color)
top_frame.grid(row=0, column=0, columnspan=5, sticky="ew", padx=20, pady=(15, 10))

# Mode toggle button (styled)
mode_frame = tk.Frame(top_frame, bg=operator_bg, relief="flat", bd=0)
mode_frame.pack(side="left")

def toggle_mode():
    current = mode_var.get()
    mode_var.set("full" if current == "simple" else "simple")
    draw_buttons()
    update_mode_button()

def update_mode_button():
    mode_text = "Scientific" if mode_var.get() == "simple" else "Standard"
    mode_button.config(text=f"⚙ {mode_text}")

mode_button = tk.Button(mode_frame, text="⚙ Scientific", font=small_font, 
                       command=toggle_mode, bg=operator_bg, fg=fg_color,
                       activebackground=operator_hover, activeforeground=fg_color,
                       bd=0, padx=15, pady=5, cursor="hand2")
mode_button.pack()

# Title label with gradient effect
title_label = tk.Label(top_frame, text="Calculator", font=title_font,
                      bg=bg_color, fg=fg_color)
title_label.pack(side="right", padx=(0, 50))

# Display frame
display_frame = tk.Frame(root, bg=input_bg, relief="flat", bd=2)
display_frame.grid(row=1, column=0, columnspan=5, padx=20, pady=(5, 15), sticky="ew")

# Input display with shadow effect
input_var = tk.StringVar()
input_entry = tk.Entry(display_frame, textvariable=input_var, font=display_font, 
                      bd=0, relief="flat", justify='right',
                      bg=input_bg, fg=input_fg, insertbackground=accent_color)
input_entry.pack(fill="both", padx=15, pady=(15, 5))

# Result display
result_var = tk.StringVar(value="")
result_label = tk.Label(display_frame, textvariable=result_var, font=result_font, 
                       anchor="e", bg=input_bg, fg=accent_color)
result_label.pack(fill="x", padx=15, pady=(0, 10))

# History tracking
history = []
history_index = -1

# Button handlers with animations
def append_to_input(value):
    current = input_var.get()
    # Smart parentheses handling
    if value in ['sin(', 'cos(', 'tan(', 'log(', 'sqrt(', 'fact(', 'sum(', 
                 'sec(', 'cosec(', 'cot(', 'asin(', 'acos(', 'atan(', 
                 'acot(', 'asec(', 'acosec(', 'exp(']:
        input_var.set(current + value)
        input_entry.icursor(len(input_var.get()))
    else:
        input_var.set(current + str(value))

def clear_input():
    input_var.set("")
    result_var.set("")

def backspace():
    current = input_var.get()
    input_var.set(current[:-1])

def calculate():
    expr = input_var.get()
    if not expr:
        return
    
    try:
        # Replace display symbols with Python operators
        expr = expr.replace('×', '*').replace('÷', '/').replace('π', 'pi').replace('e', 'e')
        
        # Custom function handling
        if expr.startswith("sec("):
            num = float(expr[4:-1])
            res = sec_func(num)
        elif expr.startswith("cosec("):
            num = float(expr[6:-1])
            res = cosec_func(num)
        elif expr.startswith("cot("):
            num = float(expr[4:-1])
            res = cot_func(num)
        elif expr.startswith("acot("):
            num = float(expr[5:-1])
            res = acot_func(num)
        elif expr.startswith("asec("):
            num = float(expr[5:-1])
            res = asec_func(num)
        elif expr.startswith("acosec("):
            num = float(expr[7:-1])
            res = acosec_func(num)
        elif expr.startswith("fact("):
            num = float(expr[5:-1])
            res = fact_func(int(num))
        elif expr.startswith("sum("):
            num = float(expr[4:-1])
            res = sumation_func(num)
        else:
            # Convert to radians for trig functions
            expr = re.sub(r'sin\(([\d.]+)\)', lambda m: f'sin(radians({m.group(1)}))', expr)
            expr = re.sub(r'cos\(([\d.]+)\)', lambda m: f'cos(radians({m.group(1)}))', expr)
            expr = re.sub(r'tan\(([\d.]+)\)', lambda m: f'tan(radians({m.group(1)}))', expr)
            res = eval(expr)
        
        # Format result
        if isinstance(res, float):
            if res.is_integer():
                formatted_result = str(int(res))
            else:
                formatted_result = f"{res:.8g}"
        else:
            formatted_result = str(res)
        
        result_var.set(f"= {formatted_result}")
        
        # Add to history
        history.append(f"{input_var.get()} = {formatted_result}")
        
    except ZeroDivisionError:
        result_var.set("Error: Division by zero")
    except ValueError as e:
        result_var.set(f"Error: {str(e)}")
    except Exception as e:
        result_var.set("Error: Invalid expression")

def square():
    try:
        val = float(input_var.get())
        input_var.set(str(val ** 2))
    except Exception:
        result_var.set("Error: Invalid input")

# Button creation with hover effects
def create_button(parent, text, command, row, col, bg=None, fg=None, width=6, height=2, colspan=1):
    if bg is None:
        bg = btn_bg
    if fg is None:
        fg = btn_fg
    
    btn = tk.Button(parent, text=text, font=button_font, command=command,
                   width=width, height=height, bg=bg, fg=fg,
                   activebackground=btn_active, activeforeground=fg,
                   bd=0, relief="flat", cursor="hand2")
    
    # Hover effects
    def on_enter(e):
        if bg == operator_bg:
            btn.config(bg=operator_hover)
        elif bg == equal_bg:
            btn.config(bg=equal_hover)
        else:
            btn.config(bg=btn_hover)
    
    def on_leave(e):
        btn.config(bg=bg)
    
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    
    btn.grid(row=row, column=col, columnspan=colspan, padx=2, pady=2, sticky="nsew")
    return btn

# Clear all buttons
def clear_buttons():
    for widget in root.grid_slaves():
        if int(widget.grid_info()["row"]) >= 2:
            widget.grid_forget()

# Button frame
button_frame = tk.Frame(root, bg=bg_color)
button_frame.grid(row=2, column=0, columnspan=5, padx=15, pady=(0, 15), sticky="nsew")

# Configure grid weights
for i in range(4):
    button_frame.columnconfigure(i, weight=1)

# Draw buttons based on mode
def draw_buttons():
    clear_buttons()
    
    # Recreate button frame
    global button_frame
    button_frame = tk.Frame(root, bg=bg_color)
    button_frame.grid(row=2, column=0, columnspan=5, padx=15, pady=(0, 15), sticky="nsew")
    
    for i in range(4):
        button_frame.columnconfigure(i, weight=1)
    
    if mode_var.get() == "simple":
        # Row 0 - Clear and operations
        create_button(button_frame, 'C', clear_input, 0, 0, bg=operator_bg)
        create_button(button_frame, '⌫', backspace, 0, 1, bg=operator_bg)
        create_button(button_frame, '%', lambda: append_to_input('%'), 0, 2, bg=operator_bg)
        create_button(button_frame, '÷', lambda: append_to_input('/'), 0, 3, bg=operator_bg)
        
        # Row 1-3 - Numbers and operations
        numbers = [
            ['7', '8', '9', '×'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+']
        ]
        
        for r, row in enumerate(numbers, start=1):
            for c, num in enumerate(row):
                if num in ['×', '-', '+']:
                    op = '*' if num == '×' else num
                    create_button(button_frame, num, lambda o=op: append_to_input(o), r, c, bg=operator_bg)
                else:
                    create_button(button_frame, num, lambda n=num: append_to_input(n), r, c)
        
        # Row 4 - Bottom row
        create_button(button_frame, '0', lambda: append_to_input('0'), 4, 0, colspan=2)
        create_button(button_frame, '.', lambda: append_to_input('.'), 4, 2)
        create_button(button_frame, '=', calculate, 4, 3, bg=equal_bg, fg="#ffffff")
        
    else:  # Scientific mode
        # Row 0 - Clear and basic operations
        create_button(button_frame, 'C', clear_input, 0, 0, bg=operator_bg)
        create_button(button_frame, '(', lambda: append_to_input('('), 0, 1, bg=operator_bg)
        create_button(button_frame, ')', lambda: append_to_input(')'), 0, 2, bg=operator_bg)
        create_button(button_frame, '÷', lambda: append_to_input('/'), 0, 3, bg=operator_bg)
        
        # Row 1-3 - Numbers and operations
        numbers = [
            ['7', '8', '9', '×'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+']
        ]
        
        for r, row in enumerate(numbers, start=1):
            for c, num in enumerate(row):
                if num in ['×', '-', '+']:
                    op = '*' if num == '×' else num
                    create_button(button_frame, num, lambda o=op: append_to_input(o), r, c, bg=operator_bg)
                else:
                    create_button(button_frame, num, lambda n=num: append_to_input(n), r, c)
        
        # Row 4 - Bottom number row
        create_button(button_frame, '0', lambda: append_to_input('0'), 4, 0)
        create_button(button_frame, '.', lambda: append_to_input('.'), 4, 1)
        create_button(button_frame, '⌫', backspace, 4, 2, bg=operator_bg)
        create_button(button_frame, '=', calculate, 4, 3, bg=equal_bg, fg="#ffffff")
        
        # Scientific functions
        sci_functions = [
            ['sin', 'cos', 'tan', 'log'],
            ['asin', 'acos', 'atan', 'ln'],
            ['x²', 'xʸ', '√', 'π'],
            ['sec', 'csc', 'cot', 'e'],
            ['!', 'Σ', 'exp', '%']
        ]
        
        for r, row in enumerate(sci_functions, start=5):
            for c, func in enumerate(row):
                if func == 'x²':
                    create_button(button_frame, func, square, r, c, bg="#2d1b69")
                elif func == 'xʸ':
                    create_button(button_frame, func, lambda: append_to_input('**'), r, c, bg="#2d1b69")
                elif func == '√':
                    create_button(button_frame, func, lambda: append_to_input('sqrt('), r, c, bg="#2d1b69")
                elif func == 'π':
                    create_button(button_frame, func, lambda: append_to_input('pi'), r, c, bg="#2d1b69")
                elif func == 'e':
                    create_button(button_frame, func, lambda: append_to_input('e'), r, c, bg="#2d1b69")
                elif func == '!':
                    create_button(button_frame, func, lambda: append_to_input('fact('), r, c, bg="#2d1b69")
                elif func == 'Σ':
                    create_button(button_frame, func, lambda: append_to_input('sum('), r, c, bg="#2d1b69")
                elif func == 'ln':
                    create_button(button_frame, func, lambda: append_to_input('log('), r, c, bg="#2d1b69")
                elif func == 'csc':
                    create_button(button_frame, func, lambda: append_to_input('cosec('), r, c, bg="#2d1b69")
                elif func == '%':
                    create_button(button_frame, func, lambda: append_to_input('%'), r, c, bg="#2d1b69")
                else:
                    create_button(button_frame, func, lambda f=func: append_to_input(f'{f}('), r, c, bg="#2d1b69")

# Keyboard bindings
def key_press(event):
    key = event.char
    if key.isdigit() or key in ['.', '+', '-', '*', '/', '%', '(', ')']:
        append_to_input(key)
    elif key == '\r':  # Enter key
        calculate()
    elif key == '\x08':  # Backspace
        backspace()
    elif key == '\x1b':  # Escape
        clear_input()

root.bind('<Key>', key_press)

# Status bar
status_frame = tk.Frame(root, bg="#0a0a1a", height=30)
status_frame.grid(row=3, column=0, columnspan=5, sticky="ew")
status_frame.grid_propagate(False)

# Version and date
version_label = tk.Label(status_frame, text="v2.0", font=small_font, 
                        bg="#0a0a1a", fg="#666")
version_label.pack(side="left", padx=10)

date_label = tk.Label(status_frame, text=datetime.now().strftime("%Y-%m-%d"), 
                     font=small_font, bg="#0a0a1a", fg="#666")
date_label.pack(side="right", padx=10)

# Initial draw
draw_buttons()

# Center window on screen
root.update_idletasks()
width = root.winfo_width()
height = root.winfo_height()
x = (root.winfo_screenwidth() // 2) - (width // 2)
y = (root.winfo_screenheight() // 2) - (height // 2)
root.geometry(f'{width}x{height}+{x}+{y}')

root.mainloop()