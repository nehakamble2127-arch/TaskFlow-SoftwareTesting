from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# DATABASE CONFIG
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///taskflow.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# USER MODEL
class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(100), nullable=False)

    password = db.Column(db.String(100), nullable=False)


# TASK MODEL
class Task(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)

    completed = db.Column(db.Boolean, default=False)


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# SIGNUP
@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        username = request.form["username"]

        email = request.form["email"]

        password = request.form["password"]

        new_user = User(
            username=username,
            email=email,
            password=password
        )

        db.session.add(new_user)

        db.session.commit()

        return redirect("/login")

    return render_template("signup.html")


# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]

        password = request.form["password"]

        user = User.query.filter_by(
            email=email,
            password=password
        ).first()

        if user:
            return redirect("/dashboard")

        else:
            return "Invalid Credentials"

    return render_template("login.html")


# DASHBOARD
@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():

    if request.method == "POST":

        title = request.form["title"]

        new_task = Task(title=title)

        db.session.add(new_task)

        db.session.commit()

    tasks = Task.query.all()

    return render_template(
        "dashboard.html",
        tasks=tasks
    )


# DELETE TASK
@app.route("/delete/<int:id>")
def delete_task(id):

    task = Task.query.get(id)

    db.session.delete(task)

    db.session.commit()

    return redirect("/dashboard")


# COMPLETE TASK
@app.route("/complete/<int:id>")
def complete_task(id):

    task = Task.query.get(id)

    task.completed = True

    db.session.commit()

    return redirect("/dashboard")


# CREATE DATABASE
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)