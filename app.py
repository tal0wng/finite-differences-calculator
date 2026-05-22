from flask import Flask, render_template, request

from methods.finite_differences import solve_finite_difference
from utils.safe_parser import create_function


app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/discussion")
def discussion():
    return render_template("discussion.html")


@app.route("/examples")
def examples():
    return render_template("examples.html")


@app.route("/calculator", methods=["GET", "POST"])
def calculator():
    result = None
    error = None

    if request.method == "POST":
        expression = request.form.get("expression", "")
        x_value = request.form.get("x_value", "")
        h_value = request.form.get("h_value", "")
        method = request.form.get("method", "")

        try:
            x = float(x_value)
            h = float(h_value)

            if h <= 0:
                raise ValueError("Step size h must be greater than zero.")

            if method not in ["forward", "backward", "central"]:
                raise ValueError("Please select a valid method.")

            f = create_function(expression)
            result = solve_finite_difference(f, expression, x, h, method)

        except ValueError as exc:
            error = str(exc)
        except Exception:
            error = "An unexpected error occurred. Please check your input."

    return render_template("calculator.html", result=result, error=error)


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)