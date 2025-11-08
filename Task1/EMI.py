# Loan EMI Calculator
# Formula: EMI = [P * R * (1 + R)^N] / [(1 + R)^N - 1]

def calculate_emi(principal, annual_interest_rate, tenure_years):
    # Convert annual interest rate to monthly and percentage to decimal
    monthly_interest_rate = (annual_interest_rate / 12) / 100
    
    # Convert years to months
    total_months = tenure_years * 12

    # EMI formula
    if monthly_interest_rate == 0:
        emi = principal / total_months
    else:
        emi = (principal * monthly_interest_rate * (1 + monthly_interest_rate) ** total_months) / \
              ((1 + monthly_interest_rate) ** total_months - 1)
    
    return emi


def main():
    print("=== Loan EMI Calculator ===")

    # User inputs
    try:
        principal = float(input("Enter the loan amount (Principal): Rs. "))
        annual_interest_rate = float(input("Enter the annual interest rate (in %): "))
        tenure_years = float(input("Enter the loan tenure (in years): "))

        # Calculate EMI
        emi = calculate_emi(principal, annual_interest_rate, tenure_years)

        # Display results
        print("\n===== EMI Calculation Result =====")
        print(f"Loan Amount (P): Rs. {principal:,.2f}")
        print(f"Annual Interest Rate: {annual_interest_rate:.2f}%")
        print(f"Loan Tenure: {tenure_years:.1f} years ({int(tenure_years * 12)} months)")
        print("----------------------------------")
        print(f"Monthly EMI: Rs. {emi:,.2f}")
        print("==================================")

    except ValueError:
        print("❌ Invalid input! Please enter numeric values only.")


# Run the program
if __name__ == "__main__":
    main()
