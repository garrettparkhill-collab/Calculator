import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

def epley_1rm(weight, reps):
    if reps == 1:
        estimate = weight
    else:
        estimate = weight * (1 + reps / 30)
    return round(estimate / 2.5) * 2.5

def calculate(event=None):
    try:
        weight = float(weight_entry.get())
        reps = int(reps_entry.get())
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter numbers only.")
        return
    if weight <= 0 or reps <= 0:
        messagebox.showerror("Invalid input", "Numbers must be greater than 0.")
        return

    result_label.configure(text=f"{epley_1rm(weight, reps):.1f} kg")
    if reps > 10:
        warning_label.configure(text="Estimates above 10 reps are less accurate.")
    else:
        warning_label.configure(text="")

last_values = ("", "")

def clear_inputs(event=None):
    global last_values
    last_values = (weight_entry.get(), reps_entry.get())
    weight_entry.delete(0, "end")
    reps_entry.delete(0, "end")
    result_label.configure(text="")
    warning_label.configure(text="")
    weight_entry.focus_set()

def undo_clear(event=None):
    weight_entry.delete(0, "end")
    reps_entry.delete(0, "end")
    weight_entry.insert(0, last_values[0])
    reps_entry.insert(0, last_values[1])
    weight_entry.focus_set()

window = ctk.CTk()
window.title("1RM Calculator")
window.geometry("340x420")

card = ctk.CTkFrame(window, corner_radius=15)
card.pack(padx=20, pady=20, fill="both", expand=True)

ctk.CTkLabel(card, text="1RM Calculator", font=("Segoe UI", 22, "bold")).pack(pady=(20, 15))

weight_entry = ctk.CTkEntry(card, placeholder_text="Weight lifted (kg)", width=220, height=36)
weight_entry.pack(pady=5)
reps_entry = ctk.CTkEntry(card, placeholder_text="Reps completed", width=220, height=36)
reps_entry.pack(pady=5)

ctk.CTkButton(card, text="Calculate", command=calculate, width=220, height=38).pack(pady=(15, 5))
ctk.CTkButton(card, text="Clear", command=clear_inputs, width=220, height=32,
              fg_color="transparent", border_width=1).pack(pady=5)

result_label = ctk.CTkLabel(card, text="", font=("Segoe UI", 30, "bold"))
result_label.pack(pady=(15, 0))
warning_label = ctk.CTkLabel(card, text="", text_color="orange", wraplength=240)
warning_label.pack()

window.bind("<Return>", calculate)
window.bind("<Escape>", clear_inputs)
window.bind("<Control-z>", undo_clear)

weight_entry.focus_set()
window.mainloop()