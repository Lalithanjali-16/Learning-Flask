from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("choice.html")


@app.route("/add", methods=["GET", "POST"])
def add():
    result = None

    if request.method == "POST":
        num1 = float(request.form["num1"])
        num2 = float(request.form["num2"])
        result = num1 + num2

    return render_template("add.html", result=result)


@app.route("/sub", methods=["GET", "POST"])
def sub():
    result = None

    if request.method == "POST":
        num1 = float(request.form["num1"])
        num2 = float(request.form["num2"])
        result = num1 - num2

    return render_template("sub.html", result=result)


@app.route("/mul", methods=["GET", "POST"])
def mul():
    result = None

    if request.method == "POST":
        num1 = float(request.form["num1"])
        num2 = float(request.form["num2"])
        result = num1 * num2

    return render_template("mul.html", result=result)


@app.route("/div", methods=["GET", "POST"])
def div():
    result = None

    if request.method == "POST":
        num1 = float(request.form["num1"])
        num2 = float(request.form["num2"])

        if num2 == 0:
            result = "Cannot divide by zero"
        else:
            result = num1 / num2

    return render_template("div.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)