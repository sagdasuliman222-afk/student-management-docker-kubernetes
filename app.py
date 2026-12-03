from flask import Flask, request, redirect, render_template, jsonify
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB_PATH = Path("library.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute(
        "CREATE TABLE IF NOT EXISTS students ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "name TEXT NOT NULL, "
        "age INTEGER NOT NULL, "
        "department TEXT NOT NULL)"
    )
    conn.commit()
    conn.close()

@app.route("/")
def index():
    conn = get_db()
    students = conn.execute("SELECT * FROM students ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("index.html", students=students)

@app.post("/add")
def add_student():
    name = request.form["name"].strip()
    age = int(request.form["age"])
    department = request.form["department"].strip()
    if name and department:
        conn = get_db()
        conn.execute(
            "INSERT INTO students(name, age, department) VALUES (?, ?, ?)",
            (name, age, department)
        )
        conn.commit()
        conn.close()
    return redirect("/")

@app.get("/search")
def search():
    q = request.args.get("q", "").strip()
    conn = get_db()
    students = conn.execute(
        "SELECT * FROM students WHERE name LIKE ? OR department LIKE ? ORDER BY id DESC",
        (f"%{q}%", f"%{q}%")
    ).fetchall()
    conn.close()
    return render_template("index.html", students=students, q=q)

@app.post("/delete/<int:student_id>")
def delete_student(student_id):
    conn = get_db()
    conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()
    return redirect("/")

@app.get("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
