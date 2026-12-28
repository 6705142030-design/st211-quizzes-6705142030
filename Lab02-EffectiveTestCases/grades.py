def calculate_grade(score: int | float) -> str:
    """Convert a numeric score (0-100) into a letter grade (A-F)."""
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        raise TypeError("Score must be a number")
    if not (0 <= score <= 100):
        raise ValueError("Score must be between 0 and 100")

    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def is_passing(score: int | float) -> bool:
    """Return True if the score earns a passing grade (60 or higher)."""
    return calculate_grade(score) != "F"