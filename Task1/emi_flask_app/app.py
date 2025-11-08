from flask import Flask, render_template, request

app = Flask(__name__)

# Function to calculate EMI
def calculate_emi(principal, annual_interest_rate, tenure_years):
    monthly_rate = (annual_interest_rate / 12) / 100
    months = tenure_years * 12

    if monthly_rate == 0:
        emi = principal / months
    else:
        emi = (principal * monthly_rate * (1 + monthly_rate) ** months) / \
              ((1 + monthly_rate) ** months - 1)

    total_payment = emi * months
    total_interest = total_payment - principal

    return emi, total_payment, total_interest


@app.route("/", methods=["GET", "POST"])
def index():
    emi = None
    total_payment = None
    total_interest = None

    if request.method == "POST":
        try:
            principal = float(request.form["principal"])
            annual_rate = float(request.form["rate"])
            tenure = float(request.form["tenure"])

            emi, total_payment, total_interest = calculate_emi(principal, annual_rate, tenure)

        except ValueError:
            emi = "Invalid input. Please enter valid numbers."

    return render_template("index.html", emi=emi, total_payment=total_payment, total_interest=total_interest)


if __name__ == "__main__":
    app.run(debug=True)
