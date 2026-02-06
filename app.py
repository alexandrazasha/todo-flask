from flask import Flask, render_template, request, redirect, url_for
from repositories.todo_repository import TodoRepository

app = Flask(__name__)

todo_repo = TodoRepository()
todo_repo.init_db()


@app.route("/")
def index():
    todos = todo_repo.get_all()
    return render_template("index.html", todos=todos)


@app.route("/add", methods=["POST"])
def add_todo():
    title = request.form.get("title", "").strip()

    if title:
        todo_repo.add(title)

    return redirect(url_for("index"))


@app.route("/toggle/<int:todo_id>", methods=["POST"])
def toggle_todo(todo_id):
    todo_repo.toggle_done(todo_id)
    return redirect(url_for("index"))


@app.route("/delete/<int:todo_id>", methods=["POST"])
def delete_todo(todo_id):
    todo_repo.delete(todo_id)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
