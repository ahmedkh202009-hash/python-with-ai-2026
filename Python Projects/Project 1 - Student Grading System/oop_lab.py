from grading import SUBJECTS, parse_mark, summarize
from students import clean_name, find_subject
from storage import parse_line
from errors import InvalidMarkError


class Student:
    def __init__(self, name, raw_marks):
        clean = clean_name(name)
        marks = {}
        for subject in SUBJECTS:
            text = raw_marks.get(subject)
            if text is None:
                raise InvalidMarkError(f"Missing mark for {subject}")
            marks[subject] = parse_mark(text)
        self.name = clean
        self._marks = marks

    @property
    def marks(self):
        return self._marks.copy()

    def summary(self):
        return summarize(self._marks)

    def update_mark(self, subject, text):
        subject = find_subject(subject)
        mark = parse_mark(text)
        self._marks[subject] = mark

    @classmethod
    def from_line(cls, line):
        name, marks = parse_line(1, line)
        raw = {subject: str(mark) for subject, mark in marks.items()}
        return cls(name, raw)

    @staticmethod
    def is_valid_mark(text):
        try:
            parse_mark(text)
            return True
        except InvalidMarkError:
            return False

    def __str__(self):
        s = self.summary()
        return f"{self.name}: {s['average']:.1f} ({s['grade']})"