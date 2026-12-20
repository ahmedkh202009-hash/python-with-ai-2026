from errors import InvalidMarkError

SUBJECTS = ("Math", "Science", "English")


def parse_mark(text):
    try:
        mark = int(text)
    except ValueError as e:
        raise InvalidMarkError(f"{text!r} is not a whole number") from e

    if not 0 <= mark <= 100:
        raise InvalidMarkError(f"{mark} is outside 0 to 100")

    return mark

GRADE_BANDS = ((80, "A"), (70, "B"), (60, "C"), (50, "D"))


def total(marks):
    return sum(marks.values())


def average(marks):
    if len(marks) == 0:
        raise ValueError("Cannot average no marks")
    return total(marks) / len(marks)


def grade_for(avg):
    for minimum, letter in GRADE_BANDS:
        if avg >= minimum:
            return letter
    return "F"


def summarize(marks):
    avg = average(marks)
    return {"total": total(marks), "average": avg, "grade": grade_for(avg)}