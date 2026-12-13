from grading import SUBJECTS
from students import ranking


def format_report(students):
    if not students:
        return "No students yet."

    rows = ranking(students)
    lines = []

    heading = f"{'Rank':<6}{'Name':<14}"
    for subject in SUBJECTS:
        heading += f"{subject:>9}"
    heading += f"{'Total':>8}{'Avg':>7}  Grade"
    lines.append(heading)

    for rank, (name, summary) in enumerate(rows, start=1):
        marks = students[name]
        line = f"{rank:<6}{name:<14}"
        for subject in SUBJECTS:
            line += f"{marks[subject]:>9}"
        line += f"{summary['total']:>8}{summary['average']:>7.1f}  {summary['grade']}"
        lines.append(line)

    top_name, top = rows[0]
    low_name, low = rows[-1]
    lines.append("")
    lines.append(f"Top: {top_name} (average {top['average']:.1f})")
    lines.append(f"Lowest: {low_name} (average {low['average']:.1f})")

    return "\n".join(lines)