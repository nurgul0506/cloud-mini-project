import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
tasks = []


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        if title:
            tasks.append({"title": title, "done": False})
        return redirect(url_for("home"))
    return render_template("index.html", tasks=tasks)


@app.route("/done/<int:task_id>")
def done(task_id):
    if 0 <= task_id < len(tasks):
        tasks[task_id]["done"] = True
    return redirect(url_for("home"))


@app.route("/delete/<int:task_id>")
def delete(task_id):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
    return redirect(url_for("home"))


@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    # debug тек жергілікті ортада қосылады (FLASK_DEBUG=1)
    app.run(host="0.0.0.0", port=port, debug=os.environ.get("FLASK_DEBUG") == "1")
