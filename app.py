
import os
from flask import Flask, render_template

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "development-only-key")

students = [
    {"id": 4821, "name": "Ali", "grade": 72},
    {"id": 4822, "name": "Sara", "grade": 65},
    {"id": 4823, "name": "Ahmed", "grade": 58}
]


@app.route("/")
def home():
    return render_template("index.html", students=students)


@app.route("/students")
def student_list():
    return render_template("students.html", students=students)


@app.route("/grades/<int:student_id>")
def grades(student_id):
    student = next(
        (s for s in students if s["id"] == student_id),
        None
    )

    if student is None:
        return render_template("error.html"), 404

    return render_template("grades.html", student=student)


if __name__ == "__main__":
 app.run(host="0.0.0.0", port=5001)
