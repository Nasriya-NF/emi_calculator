import tkinter as tk
from tkinter import messagebox

# Function to calculate EMI
def calculate_emi():
    try:
        # Get user inputs
        principal = float(principal_entry.get())
        annual_interest_rate = float(interest_entry.get())
        tenure_years = float(tenure_entry.get())

        # Convert annual rate to monthly and years to months
        monthly_rate = (annual_interest_rate / 12) / 100
        months = tenure_years * 12

        # Calculate EMI
        if monthly_rate == 0:
            emi = principal / months
        else:
            emi = (principal * monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)

        # Display the result
        result_label.config(
            text=f"Monthly EMI: Rs. {emi:,.2f}",
            fg="green",
            font=("Arial", 12, "bold")
        )

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values for all fields.")


# Main window
root = tk.Tk()
root.title("Loan EMI Calculator")
root.geometry("400x350")
root.config(bg="#f0f0f0")

# Heading
tk.Label(root, text="Loan EMI Calculator", font=("Arial", 16, "bold"), bg="#f0f0f0", fg="#2c3e50").pack(pady=15)

# Input Fields
tk.Label(root, text="Loan Amount (Rs.):", font=("Arial", 11), bg="#f0f0f0").pack()
principal_entry = tk.Entry(root, font=("Arial", 11))
principal_entry.pack(pady=5)

tk.Label(root, text="Annual Interest Rate (%):", font=("Arial", 11), bg="#f0f0f0").pack()
interest_entry = tk.Entry(root, font=("Arial", 11))
interest_entry.pack(pady=5)

tk.Label(root, text="Loan Tenure (Years):", font=("Arial", 11), bg="#f0f0f0").pack()
tenure_entry = tk.Entry(root, font=("Arial", 11))
tenure_entry.pack(pady=5)

# Calculate Button
tk.Button(root, text="Calculate EMI", font=("Arial", 12, "bold"), bg="#3498db", fg="white", padx=10, pady=5,
          command=calculate_emi).pack(pady=15)

# Result Label
result_label = tk.Label(root, text="", bg="#f0f0f0")
result_label.pack(pady=10)

# Run the main loop
root.mainloop()
