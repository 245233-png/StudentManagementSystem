
from flask import Flask, request, jsonify, render_template
from processing import process_jobs
from students import (
    get_all_students,
    add_student,
    get_student,
    update_student,
    delete_student
)

app = Flask(__name__)


def validate_student(data, student_id=None):
    if not data or "id" not in data or "name" not in data or "mark" not in data:
        return "ID, name and mark are required"

    student_id_value = str(data["id"]).strip()
    name = str(data["name"]).strip()

    if not student_id_value or not name:
        return "ID and name cannot be empty"

    try:
        mark = float(data["mark"])
    except (ValueError, TypeError):
        return "Mark must be a number"

    if mark < 0 or mark > 100:
        return "Mark must be between 0 and 100"

    existing = get_student(student_id_value)

    if existing and student_id_value != student_id:
        return "Student ID already exists"

    for student in get_all_students():
        if student["name"].lower() == name.lower() and student["id"] != student_id:
            return "Student name already exists"

    return None


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/students", methods=["GET"])
def view_students():
    return jsonify(get_all_students()), 200


@app.route("/students", methods=["POST"])
def create_student():
    data = request.get_json(silent=True)

    error = validate_student(data)

    if error:
        return jsonify({"error": error}), 400

    student = {
        "id": str(data["id"]).strip(),
        "name": str(data["name"]).strip(),
        "mark": float(data["mark"])
    }

    add_student(student)

    return jsonify({
        "message": "Student added successfully",
        "student": student
    }), 201


@app.route("/students/<student_id>", methods=["PUT"])
def edit_student(student_id):
    if not get_student(student_id):
        return jsonify({"error": "Student not found"}), 404

    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    updated_data = {
        "id": student_id,
        "name": data.get("name"),
        "mark": data.get("mark")
    }

    error = validate_student(updated_data, student_id)

    if error:
        return jsonify({"error": error}), 400

    update_student(student_id, {
        "id": student_id,
        "name": str(data["name"]).strip(),
        "mark": float(data["mark"])
    })

    return jsonify({"message": "Student updated successfully"}), 200


@app.route("/students/<student_id>", methods=["DELETE"])
def remove_student(student_id):
    if not get_student(student_id):
        return jsonify({"error": "Student not found"}), 404

    delete_student(student_id)

    return jsonify({"message": "Student deleted successfully"}), 200


# Task 5: Processing API
@app.route("/process", methods=["GET"])
def process():
    mode = request.args.get("mode")

    try:
        results, elapsed = process_jobs(mode)

        return jsonify({
            "mode": mode,
            "results": results,
            "time_seconds": round(elapsed, 2)
        }), 200

    except ValueError as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True)
