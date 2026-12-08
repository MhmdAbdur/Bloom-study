from flask import Flask, render_template

app = Flask(__name__)


@app.get("/")
def dashboard():
    return render_template("index.html", active="dashboard")


@app.get("/planner")
def planner():
    return render_template("planner.html", active="planner")


@app.get("/resources")
def resources():
    return render_template("resources.html", active="resources")


if __name__ == "__main__":
    from waitress import serve

    serve(app, host="0.0.0.0", port=8000)
