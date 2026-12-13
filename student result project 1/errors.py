class ResultError(Exception):
    pass


class InvalidNameError(ResultError):
    pass


class DuplicateStudentError(ResultError):
    pass


class StudentNotFoundError(ResultError):
    pass


class UnknownSubjectError(ResultError):
    pass


class InvalidMarkError(ResultError):
    pass


class StorageError(ResultError):
    pass


class CorruptRecordError(ResultError):
    def __init__(self, line_number, problem):
        self.line_number = line_number
        super().__init__(f"line {line_number}: {problem}")