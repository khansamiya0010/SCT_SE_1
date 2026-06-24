import tkinter as tk
from tkinter import messagebox

def convert():
    try:
        value = float(entry.get())
        unit = unit_var.get()

        if unit == "Celsius":
            C = value
            F = (C * 9/5) + 32
            K = C + 273.15
        elif unit == "Fahrenheit":
            F = value
            C = (F - 32) * 5/9
            K = C + 273.15
        elif unit == "Kelvin":
            K = value
            C = K - 273.15
            F = (C * 9/5) + 32

        celsius_result.config(text=f"Celsius:     {C:.2f} °C")
        fahrenheit_result.config(text=f"Fahrenheit:  {F:.2f} °F")
        kelvin_result.config(text=f"Kelvin:      {K:.2f} K")

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")

# Window setup
window = tk.Tk()
window.title("Temperature Converter")
window.geometry("400x350")
window.resizable(False, False)

# Title
tk.Label(window, text="Temperature Converter", font=("Arial", 16, "bold")).pack(pady=10)

# Input
tk.Label(window, text="Enter Temperature:", font=("Arial", 12)).pack()
entry = tk.Entry(window, font=("Arial", 14), width=15)
entry.pack(pady=5)

# Dropdown
tk.Label(window, text="Select Unit:", font=("Arial", 12)).pack()
unit_var = tk.StringVar(value="Celsius")
dropdown = tk.OptionMenu(window, unit_var, "Celsius", "Fahrenheit", "Kelvin")
dropdown.config(font=("Arial", 12))
dropdown.pack(pady=5)

# Convert Button
tk.Button(window, text="Convert", font=("Arial", 12, "bold"),
          bg="#4CAF50", fg="white", command=convert).pack(pady=10)

# Results
celsius_result    = tk.Label(window, text="Celsius:     —", font=("Arial", 12))
fahrenheit_result = tk.Label(window, text="Fahrenheit:  —", font=("Arial", 12))
kelvin_result     = tk.Label(window, text="Kelvin:      —", font=("Arial", 12))
celsius_result.pack()
fahrenheit_result.pack()
kelvin_result.pack()

window.mainloop()