import os

from grading import SUBJECTS, parse_mark
from students import clean_name
from errors import CorruptRecordError, InvalidNameError, InvalidMarkError, StorageError


def parse_line(line_number, line):
    parts = line.rstrip("\r\n").split("|")

    if len(parts) != 4:
        raise CorruptRecordError(line_number, f"expected 4 fields, got {len(parts)}")

    try:
        name = clean_name(parts[0])
    except InvalidNameError as e:
        raise CorruptRecordError(line_number, str(e)) from e

    marks = {}
    for subject, text in zip(SUBJECTS, parts[1:]):
        try:
            marks[subject] = parse_mark(text)
        except InvalidMarkError as e:
            raise CorruptRecordError(line_number, f"{subject}: {e}") from e

    return name, marks


def load_students(path):
    students = {}
    problems = []
    seen = set()

    try:
        with open(path, encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        return {}, []
    except UnicodeDecodeError as e:
        raise StorageError(f"'{path}' is not a valid UTF-8 text file") from e
    except OSError as e:
        raise StorageError(f"Could not read '{path}'") from e

    for line_number, line in enumerate(lines, start=1):
        if line.strip() == "":
            continue
        try:
            name, marks = parse_line(line_number, line)
            if name.lower() in seen:
                raise CorruptRecordError(line_number, f"duplicate student '{name}'")
        except CorruptRecordError as e:
            problems.append(str(e))
        else:
            seen.add(name.lower())
            students[name] = marks

    return students, problems


def remove_quietly(path):
    try:
        os.remove(path)
    except OSError:
        pass


def save_students(path, students):
    folder = os.path.dirname(path)
    temp_path = path + ".tmp"

    try:
        if folder:
            os.makedirs(folder, exist_ok=True)

        with open(temp_path, "w", encoding="utf-8") as file:
            for name, marks in students.items():
                values = [str(marks[subject]) for subject in SUBJECTS]
                file.write(name + "|" + "|".join(values) + "\n")

        os.replace(temp_path, path)
    except OSError as e:
        raise StorageError(f"Could not save to '{path}'") from e
    finally:
        remove_quietly(temp_path)