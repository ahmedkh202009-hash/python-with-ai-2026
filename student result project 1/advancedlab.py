from grading import summarize


class NameIterator:
    def __init__(self, names):
        self._names = names
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._names):
            raise StopIteration
        name = self._names[self._index]
        self._index += 1
        return name


class StudentNames:
    def __init__(self, students):
        self._students = students

    def __iter__(self):
        names = sorted(self._students, key=str.lower)
        return NameIterator(names)


def failing_students(students, pass_mark=50):
    for name, marks in students.items():
        summary = summarize(marks)
        if summary["average"] < pass_mark:
            yield name, summary


def make_grade_checker(minimum):
    def passes(avg):
        return avg >= minimum
    return passes


def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


if __name__ == "__main__":
    students = {
        "Ali": {"Math": 85, "Science": 90, "English": 78},
        "Zain": {"Math": 40, "Science": 45, "English": 50},
    }
    print(list(failing_students(students)))
    print(sum(1 for _ in failing_students(students)))

    passes_50 = make_grade_checker(50)
    passes_80 = make_grade_checker(80)
    print(passes_50(70))
    print(passes_80(70))

    c1 = make_counter()
    c2 = make_counter()
    print(c1(), c1(), c2())