from flask import Flask, render_template

app = Flask(__name__)


@app.route("/about")
def about():
    return "Welcome to the website"


if __name__ == "__main__":
    app.run(debug=True)