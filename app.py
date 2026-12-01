
from flask import Flask, request, jsonify, render_template

from students import (
    students,
    add_student,
    get_students,
    update_student,
    delete_student
)

from services import calculate_grade

from constants import MIN_MARK, MAX_MARK

app = Flask(__name__)


def validate_student(data):
    """Validate student information."""

    if not isinstance(data, dict):
        return "JSON object required"

    name = data.get("name")
    mark = data.get("mark")

    if not isinstance(name, str) or not name.strip():
        return "Valid name is required"

    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        return "Marks must be numeric"

    if mark < MIN_MARK or mark > MAX_MARK:
        return "Marks must be between 0 and 100"

    return None


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/students", methods=["GET", "POST"])
def student_list():

    if request.method == "GET":
        return jsonify(get_students()), 200

    data = request.get_json(silent=True)
    error = validate_student(data)

    if error:
        return jsonify({"error": error}), 400

    student_id = max(students.keys(), default=0) + 1

    student = add_student(
        student_id,
        data["name"].strip(),
        data["mark"]
    )

    return jsonify(student), 201


@app.route("/students/<int:student_id>",
           methods=["PUT", "DELETE"])
def student_detail(student_id):

    if request.method == "PUT":

        data = request.get_json(silent=True)
        error = validate_student(data)

        if error:
            return jsonify({"error": error}), 400

        student = update_student(
            student_id,
            data["name"].strip(),
            data["mark"]
        )

        if student is None:
            return jsonify({"error": "Student not found"}), 404

        return jsonify(student), 200

    student = delete_student(student_id)

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({
        "message": "Student deleted successfully",
        "student": student
    }), 200


@app.route("/grade/<int:mark>")
def grade(mark):

    try:
        result = calculate_grade(mark)
        return jsonify({"grade": result}), 200

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


if __name__ == "__main__":
    app.run(debug=True)
