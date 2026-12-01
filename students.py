
students = {}


def add_student(student_id: int, name: str, mark: float):
    """Add a new student record."""

    if student_id in students:
        return None

    student = {
        "id": student_id,
        "name": name,
        "mark": mark
    }

    students[student_id] = student
    return student


def get_students():
    """Return all student records."""
    return list(students.values())


def update_student(student_id: int, name: str, mark: float):
    """Update an existing student."""

    if student_id not in students:
        return None

    students[student_id]["name"] = name
    students[student_id]["mark"] = mark

    return students[student_id]


def delete_student(student_id: int):
    """Delete a student record."""

    if student_id not in students:
        return None

    return students.pop(student_id)
