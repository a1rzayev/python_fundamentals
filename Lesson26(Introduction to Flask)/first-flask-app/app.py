from flask import Flask, render_template

app = Flask(__name__)

# routes, endpoints
@app.route("/<username>")
def home(username):
    return render_template(
        "index.html",
        name=username
    )

@app.route("/about")
def about():
    return "THIS IS ABOUT PAGE! WE WILL DISCUSS AND EXPLAIN EVERYTHING AFTER"

@app.route("/contact")
def contact():
    return "+994-XX-XXX-XX-XX"


# endpoint with a parameter
@app.route("/user/<username>")
def user(username):
    return f"Hello, {username}"

if __name__ == "__main__":
    app.run(debug=True)