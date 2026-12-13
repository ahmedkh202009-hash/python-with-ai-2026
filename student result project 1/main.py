import os
import sys

from errors import ResultError, StorageError
from grading import SUBJECTS, summarize
from students import add_student, check_new_name, find_key, update_mark
from storage import load_students, save_students
from report import format_report

PROJECT_FOLDER = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(PROJECT_FOLDER, "data", "results.txt")


def show_menu():
    print()
    print("=== Student Result Management ===")
    print("1. Add a student")
    print("2. View a student")
    print("3. Update a mark")
    print("4. Class report")
    print("5. Save")
    print("6. Quit")


def ask_marks():
    raw = {}
    for subject in SUBJECTS:
        raw[subject] = input(f"  {subject} mark (0-100): ")
    return raw


def show_student(students, name):
    key = find_key(students, name)
    marks = students[key]
    summary = summarize(marks)
    print(f"\n{key}")
    for subject in SUBJECTS:
        print(f"  {subject}: {marks[subject]}")
    print(f"  Total: {summary['total']}")
    print(f"  Average: {summary['average']:.1f}")
    print(f"  Grade: {summary['grade']}")


def save(students):
    save_students(DATA_FILE, students)
    print(f"Saved {len(students)} student(s) to {DATA_FILE}")


def run(students):
    unsaved = False

    while True:
        show_menu()
        choice = input("Choose 1-6: ").strip()

        try:
            if choice == "1":
                name = check_new_name(students, input("Student name: "))
                raw = ask_marks()
                name = add_student(students, name, raw)
                unsaved = True
                print(f"Added {name}.")

            elif choice == "2":
                show_student(students, input("Student name: "))

            elif choice == "3":
                name = input("Student name: ")
                subject = input("Subject: ")
                mark = input("New mark (0-100): ")
                key, subject = update_mark(students, name, subject, mark)
                unsaved = True
                print(f"Updated {subject} for {key}.")

            elif choice == "4":
                print(format_report(students))

            elif choice == "5":
                save(students)
                unsaved = False

            elif choice == "6":
                if unsaved:
                    while True:
                        answer = input("Save changes before quitting? (y/n): ").strip().lower()
                        if answer == "y":
                            save(students)
                            break
                        elif answer == "n":
                            break
                        else:
                            print("Please answer y or n.")
                print("Goodbye!")
                return

            else:
                print("Please choose a number from 1 to 6.")

        except ResultError as e:
            print("Error:", e)


def main():
    try:
        students, problems = load_students(DATA_FILE)
    except StorageError as e:
        print("Error:", e)
        return 1

    for problem in problems:
        print("Skipped bad record:", problem)
    if problems:
        print("Warning: saving will drop the skipped records. Copy the original file first if it is important.")

    try:
        run(students)
    except Exception as e:
        print(f"Unexpected error: {type(e).__name__}: {e}")
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())