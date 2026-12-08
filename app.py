
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tasks = [
    {"id": 1, "title": "Complete Azure Assignment", "done": False},
    {"id": 2, "title": "Study Deep Learning", "done": True},
    {"id": 3, "title": "Prepare FYP Documentation", "done": False}
]

@app.route("/")
def home():
    completed = sum(1 for task in tasks if task["done"])
    return render_template("index.html",
                           total=len(tasks),
                           completed=completed)

@app.route("/tasks")
def task_page():
    return render_template("tasks.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()

    if title:
        new_id = max([task["id"] for task in tasks], default=0) + 1
        tasks.append({
            "id": new_id,
            "title": title,
            "done": False
        })

    return redirect(url_for("task_page"))

@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            break

    return redirect(url_for("task_page"))

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    global tasks
    tasks = [task for task in tasks if task["id"] != task_id]
    return redirect(url_for("task_page"))

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)
