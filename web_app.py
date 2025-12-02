from flask import Flask, render_template, redirect, url_for, request, flash, jsonify, session
import json
import os
from datetime import datetime, date, timedelta

app = Flask(__name__)
# Local development secret key for flash messages; fine to keep simple here.
app.secret_key = "dev-secret-key"

# Add context processor for template functions
@app.context_processor
def inject_now():
    return {'now': date.today}

DATA_FILE = "todos.json"
NOTIFICATIONS_FILE = "notifications.json"


def load_notifications():
    """Load notification settings."""
    if not os.path.exists(NOTIFICATIONS_FILE):
        return {}
    try:
        with open(NOTIFICATIONS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {}


def save_notifications(notifications):
    """Save notification settings."""
    with open(NOTIFICATIONS_FILE, "w", encoding="utf-8") as f:
        json.dump(notifications, f, indent=2)


def get_due_soon_tasks(todos):
    """Get tasks due soon (today, tomorrow, or overdue)."""
    today = date.today()
    due_soon = []
    
    for idx, todo in enumerate(todos):
        if todo.get("done") or not todo.get("due_date"):
            continue
        
        due_date = datetime.strptime(todo["due_date"], "%Y-%m-%d").date()
        days_until = (due_date - today).days
        
        if days_until < 2:  # Overdue or due within 1 day
            due_soon.append({
                "index": idx,
                "title": todo["title"],
                "due_date": todo["due_date"],
                "priority": todo["priority"],
                "days_until": days_until,
                "status": "overdue" if days_until < 0 else "today" if days_until == 0 else "tomorrow"
            })
    
    return sorted(due_soon, key=lambda x: x["days_until"])


def get_notification_alerts():
    """Get formatted notification alerts for display."""
    todos = [normalize_todo(t) for t in load_todos()]
    due_soon = get_due_soon_tasks(todos)
    
    alerts = []
    for task in due_soon:
        if task["status"] == "overdue":
            alerts.append({
                "type": "danger",
                "icon": "⏰",
                "message": f"OVERDUE: '{task['title']}' was due on {task['due_date']}"
            })
        elif task["status"] == "today":
            alerts.append({
                "type": "warning",
                "icon": "📍",
                "message": f"DUE TODAY: '{task['title']}' is due today!"
            })
        elif task["status"] == "tomorrow":
            alerts.append({
                "type": "info",
                "icon": "📅",
                "message": f"DUE TOMORROW: '{task['title']}' is due tomorrow"
            })
    
    return alerts


def load_todos():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def save_todos(todos):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, indent=2)


def normalize_todo(todo):
    """Ensure a todo dict has all expected fields."""
    return {
        "title": todo.get("title", ""),
        "done": bool(todo.get("done", False)),
        "priority": todo.get("priority", "medium"),
        "due_date": todo.get("due_date"),
        "notes": todo.get("notes", ""),
        "created_at": todo.get("created_at")
        or datetime.now().strftime("%Y-%m-%d %H:%M"),
    }


@app.route("/")
def index():
    todos = [normalize_todo(t) for t in load_todos()]
    # Save back normalized data so CLI and web stay consistent.
    save_todos(todos)
    
    # Calculate stats
    total = len(todos)
    completed = sum(1 for t in todos if t.get("done"))
    
    # Get notification alerts
    alerts = get_notification_alerts()
    
    return render_template("index.html", todos=todos, total=total, completed=completed, alerts=alerts)


@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()
    if not title:
        flash("Task title cannot be empty.")
        return redirect(url_for("index"))

    priority = request.form.get("priority", "medium")
    due_date = request.form.get("due_date") or None
    notes = request.form.get("notes", "").strip()

    todos = load_todos()
    todos.append(
        {
            "title": title,
            "done": False,
            "priority": priority,
            "due_date": due_date,
            "notes": notes,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        }
    )
    save_todos(todos)
    return redirect(url_for("index"))


@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle(task_id):
    todos = load_todos()
    if 0 <= task_id < len(todos):
        todos[task_id]["done"] = not todos[task_id].get("done", False)
        save_todos(todos)
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    todos = load_todos()
    if 0 <= task_id < len(todos):
        todos.pop(task_id)
        save_todos(todos)
    return redirect(url_for("index"))


@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit(task_id):
    todos = load_todos()
    if not (0 <= task_id < len(todos)):
        flash("Task not found.")
        return redirect(url_for("index"))

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        if not title:
            flash("Task title cannot be empty.")
            return redirect(url_for("edit", task_id=task_id))

        priority = request.form.get("priority", "medium")
        due_date = request.form.get("due_date") or None
        notes = request.form.get("notes", "").strip()

        todo = todos[task_id]
        todo["title"] = title
        todo["priority"] = priority
        todo["due_date"] = due_date
        todo["notes"] = notes
        save_todos(todos)
        return redirect(url_for("index"))

    # GET request: show edit form
    todo = normalize_todo(todos[task_id])
    return render_template("edit.html", task_id=task_id, todo=todo)


@app.route("/clear-completed", methods=["POST"])
def clear_completed():
    todos = load_todos()
    todos = [t for t in todos if not t.get("done")]
    save_todos(todos)
    return redirect(url_for("index"))


if __name__ == "__main__":
    # debug=True enables hot reloading while you tweak the app.
    app.run(debug=True)
