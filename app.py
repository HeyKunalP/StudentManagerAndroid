
from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)

DATABASE = os.path.join(app.root_path, "students.db")


# Database connection
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create database table
def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            mobile TEXT NOT NULL,
            course TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Home page
@app.route("/")
def home():
    conn = get_db_connection()

    students = conn.execute(
        "SELECT * FROM students ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return render_template("index.html", students=students)


# Add student
@app.route("/add", methods=["POST"])
def add_student():

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    mobile = request.form.get("mobile", "").strip()
    course = request.form.get("course", "").strip()

    if not all([name, email, mobile, course]):
        return "Please fill all fields", 400

    conn = get_db_connection()

    conn.execute("""
        INSERT INTO students (name, email, mobile, course)
        VALUES (?, ?, ?, ?)
    """, (name, email, mobile, course))

    conn.commit()
    conn.close()

    return redirect("/")


# Delete student
@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Edit student
@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):

    conn = get_db_connection()

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        mobile = request.form.get("mobile", "").strip()
        course = request.form.get("course", "").strip()

        if not all([name, email, mobile, course]):
            conn.close()
            return "Please fill all fields", 400

        cursor = conn.execute("""
            UPDATE students
            SET name=?, email=?, mobile=?, course=?
            WHERE id=?
        """, (name, email, mobile, course, student_id))

        conn.commit()

        if cursor.rowcount == 0:
            conn.close()
            return "Student not found", 404

        conn.close()

        return redirect("/")

    student = conn.execute(
        "SELECT * FROM students WHERE id=?",
        (student_id,)
    ).fetchone()

    conn.close()

    if student is None:
        return "Student not found", 404

    return render_template("edit.html", student=student)


if __name__ == "__main__":
    create_table()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
