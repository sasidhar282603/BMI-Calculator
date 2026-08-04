import tkinter as tk
from tkinter import messagebox

def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height_cm = float(height_entry.get())

        if weight <= 0 or height_cm <= 0:
            messagebox.showerror("Error", "Please enter positive values!")
            return

        # Convert cm to meters
        height_m = height_cm / 100

        # BMI Formula
        bmi = weight / (height_m ** 2)

        # BMI Category
        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal Weight"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        result_label.config(
            text=f"Your BMI: {bmi:.2f}\nCategory: {category}"
        )

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers!")

# Create Window
root = tk.Tk()
root.title("Advanced BMI Calculator")
root.geometry("400x300")

# Heading
heading = tk.Label(root, text="BMI Calculator", font=("Arial", 16, "bold"))
heading.pack(pady=10)

# Weight Input
tk.Label(root, text="Weight (kg):").pack()
weight_entry = tk.Entry(root)
weight_entry.pack(pady=5)

# Height Input
tk.Label(root, text="Height (cm):").pack()
height_entry = tk.Entry(root)
height_entry.pack(pady=5)

# Calculate Button
calc_btn = tk.Button(root, text="Calculate BMI", command=calculate_bmi)
calc_btn.pack(pady=10)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

# Run App
root.mainloop()