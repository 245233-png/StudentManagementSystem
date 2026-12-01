
from constants import (
    MIN_MARK,
    MAX_MARK,
    GRADE_A,
    GRADE_B,
    GRADE_C,
    GRADE_D
)


def calculate_grade(mark: float) -> str:
    """Calculate student grade using marks."""

    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError("Marks must be numeric")

    if mark < MIN_MARK or mark > MAX_MARK:
        raise ValueError("Marks must be between 0 and 100")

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
