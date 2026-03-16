from flask import Flask, render_template, request, redirect

app = Flask(__name__)

users = {}

@app.route("/")
def login():
    return render_template("login.html")


@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/register_user", methods=["POST"])
def register_user():

    email = request.form["email"]
    password = request.form["password"]

    users[email] = password

    return redirect("/")


@app.route("/login_user", methods=["POST"])
def login_user():

    email = request.form["email"]
    password = request.form["password"]

    if email in users and users[email] == password:
        return redirect("/dashboard")
    else:
        return "Invalid Login"


if __name__ == "__main__":
    app.run(debug=True)