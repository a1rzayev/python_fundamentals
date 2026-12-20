from flask import Flask, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3

app = Flask(__name__)
app.secret_key = "12345"



db = sqlite3.connect("students.db")
db.execute("""CREATE TABLE IF NOT EXISTS students (
username TEXT UNIQUE,
email TEXT UNIQUE,
password TEXT,
birthyear INTEGER,
gender TEXT
)""")
db.commit()
db.close()



@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        birthyear = request.form["birthyear"]
        gender = request.form["gender"]

        if len(password) < 8:
            return "Password must be at least 8 characters!"

        hashed = generate_password_hash(password)

        db = sqlite3.connect("students.db")

        try:
            db.execute(
                "INSERT INTO students VALUES (?, ?, ?, ?, ?)",
                (username, email, hashed, birthyear, gender)
            )
            db.commit()
        except sqlite3.IntegrityError:
            db.close()
            return "Username or email already exists!"

        db.close()
        return redirect("/login")

    return render_template("register.html")



@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        db = sqlite3.connect("students.db")

        user = db.execute(
            "SELECT * FROM students WHERE email=?", (email,)
        ).fetchone()

        db.close()

        if user and check_password_hash(user[2], password):
            session["username"] = user[0]
            return redirect("/home")

        return "Wrong email or password!"

    return render_template("login.html")

@app.route("/home")
def home():
    if "username" in session:
        return render_template("home.html")

    return redirect("/login")



@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


app.run(debug=True)