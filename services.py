from constants import (
    GRADE_A,
    GRADE_B,
    GRADE_C,
    GRADE_D,
    MIN_MARK,
    MAX_MARK
)

def calculate_grade(mark):

    if not isinstance(mark, (int, float)) or isinstance(mark, bool):
        raise ValueError("Mark must be a number")

    if mark < MIN_MARK or mark > MAX_MARK:
        raise ValueError("Mark must be between 0 and 100")

    if mark >= GRADE_A:
        return "A"
    elif mark >= GRADE_B:
        return "B"
    elif mark >= GRADE_C:
        return "C"
    elif mark >= GRADE_D:
        return "D"
    else:
        return "F"