from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/card", methods=["POST"])
def card():
    name = request.form["name"]
    return render_template("card.html", name=name)

if __name__ == "__main__":
    app.run(debug=True)
