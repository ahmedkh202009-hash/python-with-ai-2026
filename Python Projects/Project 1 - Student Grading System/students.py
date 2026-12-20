from grading import SUBJECTS, parse_mark, summarize
from errors import InvalidNameError, DuplicateStudentError, StudentNotFoundError, UnknownSubjectError, InvalidMarkError


def clean_name(name):
    name = name.strip()

    if name == "":
        raise InvalidNameError("Name cannot be empty")

    if len(name) > 12:
        raise InvalidNameError("Name is longer than 12 characters")

    if "|" in name:
        raise InvalidNameError("Name cannot contain the | character")

    if "\n" in name or "\r" in name:
        raise InvalidNameError("Name cannot contain line breaks")

    return name


def check_new_name(students, name):
    name = clean_name(name)

    for existing in students:
        if existing.lower() == name.lower():
            raise DuplicateStudentError(f"'{existing}' is already in the class")

    return name


def find_key(students, name):
    wanted = name.strip().lower()

    for existing in students:
        if existing.lower() == wanted:
            return existing

    raise StudentNotFoundError(f"No student named '{name.strip()}'")


def find_subject(text):
    wanted = text.strip().lower()

    for subject in SUBJECTS:
        if subject.lower() == wanted:
            return subject

    raise UnknownSubjectError(
        f"Unknown subject '{text.strip()}'. Choose from: {', '.join(SUBJECTS)}"
    )


def add_student(students, name, raw_marks):
    name = check_new_name(students, name)

    marks = {}
    for subject in SUBJECTS:
        text = raw_marks.get(subject)
        if text is None:
            raise InvalidMarkError(f"Missing mark for {subject}")
        try:
            marks[subject] = parse_mark(text)
        except InvalidMarkError as e:
            raise InvalidMarkError(f"{subject}: {e}") from e

    students[name] = marks
    return name


def update_mark(students, name, subject_text, text):
    key = find_key(students, name)
    subject = find_subject(subject_text)
    mark = parse_mark(text)
    students[key][subject] = mark
    return key, subject

def ranking(students):
    rows = []
    for name, marks in students.items():
        rows.append((name, summarize(marks)))

    rows.sort(key=lambda row: row[0].lower())
    rows.sort(key=lambda row: row[1]["average"], reverse=True)
    return rows