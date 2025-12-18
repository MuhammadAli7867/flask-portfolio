from python_codes.Calculator import calculator
import os
from flask import Flask, render_template, request, abort

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/programs")
def programs():
    return render_template("programs.html")


@app.route("/run", methods=["POST"])
def run_code():
    try:
        number = int(request.form["number"])
        result = f"Square of {number} is {number * number}"
    except ValueError:
        result = "Invalid input"

    return render_template("programs.html", output=result)


@app.route("/code/<filename>")
def show_code(filename):
    # allow only .py files
    if not filename.endswith(".py"):
        abort(404)

    base_dir = os.path.abspath("python_codes")
    file_path = os.path.abspath(os.path.join(base_dir, filename))

    # prevent path traversal
    if not file_path.startswith(base_dir):
        abort(403)

    try:
        with open(file_path, "r") as f:
            code = f.read()
    except FileNotFoundError:
        code = "File not found"

    return render_template(
        "show_code.html",
        code=code,
        filename=filename
    )


if __name__ == "__main__":
    app.run(debug=True)

@app.route("/run-calculator", methods=["POST"])
def run_calculator():
    a = int(request.form["a"])
    b = int(request.form["b"])
    operation = request.form["operation"]

    result = calculator(a, b, operation)

    return render_template("programs.html", result=result)

