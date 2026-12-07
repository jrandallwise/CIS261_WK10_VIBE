#Jesse Wise
#CIS261
#WK10 VIBE Coding


class Student:
    def __init__(self, name, student_id, test_scores):
        self.name = name
        self.id = student_id
        self.test_scores = test_scores
        self.average = sum(test_scores) / len(test_scores)
        self.grade = calculate_grade(self.average)


DATA_FILE = "student_grades.txt"


class ExitRequested(Exception):
    pass


def calculate_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def load_students():
    students = []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                try:
                    name, student_id = fields[:2]
                    scores = [float(score) for score in fields[2:5]]
                    float(fields[5])
                    if fields[6] not in {"A", "B", "C", "D", "F"}:
                        raise ValueError("invalid letter grade")
                    if any(score < 0 or score > 100 for score in scores):
                        raise ValueError("scores must be between 0 and 100")
                    students.append(Student(name, student_id, scores))
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")
    except FileNotFoundError:
        print(f"No saved records found. New records will be saved to {DATA_FILE}.")
    except OSError as error:
        print(f"Could not read {DATA_FILE}: {error}")
    return students


def save_students(students):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            for student in students:
                scores = "|".join(f"{score:.2f}" for score in student.test_scores)
                file.write(
                    f"{student.name}|{student.id}|{scores}|"
                    f"{student.average:.2f}|{student.grade}\n"
                )
        print(f"Saved {len(students)} student record(s) to {DATA_FILE}.")
        return True
    except OSError as error:
        print(f"Could not save {DATA_FILE}: {error}")
        return False


def get_input(prompt):
    value = input(prompt).strip()
    if value.casefold() in {"esc", "\x1b"}:
        raise ExitRequested
    return value


def add_student(students):
    print("\nAdd Student (type ESC at any prompt to exit)")
    name = get_input("Student name: ")
    if not name:
        print("Student name cannot be blank.")
        return
    student_id = get_input("Student ID: ")
    if not student_id:
        print("Student ID cannot be blank.")
        return

    scores = []
    for number in range(1, 4):
        while True:
            value = get_input(f"Test {number} score (0-100): ")
            try:
                score = float(value)
                if not 0 <= score <= 100:
                    print("Enter a score between 0 and 100.")
                    continue
                scores.append(score)
                break
            except ValueError:
                print("Enter a valid number.")

    student = Student(name, student_id, scores)
    students.append(student)
    print(f"Added {student.name}: average {student.average:.2f}, grade {student.grade}.")
    save_students(students)


def display_students(students):
    if not students:
        print("\nNo student records to display.")
        return

    headers = ["Name", "ID", "Test 1", "Test 2", "Test 3", "Average", "Grade"]
    rows = [
        [
            student.name,
            student.id,
            *(f"{score:.2f}" for score in student.test_scores),
            f"{student.average:.2f}",
            student.grade,
        ]
        for student in students
    ]
    widths = [
        max(len(headers[index]), *(len(row[index]) for row in rows))
        for index in range(len(headers))
    ]

    def format_row(row):
        return " | ".join(value.ljust(widths[index]) for index, value in enumerate(row))

    print()
    print(format_row(headers))
    print("-+-".join("-" * width for width in widths))
    for row in rows:
        print(format_row(row))


def display_statistics(students):
    if not students:
        print("\nNo student records available for statistics.")
        return

    highest = max(students, key=lambda student: student.average)
    lowest = min(students, key=lambda student: student.average)
    class_average = sum(student.average for student in students) / len(students)
    print("\nClass Statistics")
    print(f"Highest average: {highest.average:.2f} ({highest.name})")
    print(f"Lowest average:  {lowest.average:.2f} ({lowest.name})")
    print(f"Class average:   {class_average:.2f}")


def search_student(students):
    name = get_input("\nEnter the student name to search for (type ESC to exit): ")
    matches = [
        student for student in students if name.casefold() in student.name.casefold()
    ]
    if matches:
        display_students(matches)
    else:
        print(f"No student found matching {name!r}.")


def main():
    students = load_students()
    print("\nStudent Grade Calculator")
    try:
        while True:
            print("\nA) Add student  D) Display students  S) Class statistics")
            print("F) Find student  Type ESC to save and exit")
            choice = get_input("Choose an option: ").casefold()
            if choice == "a":
                add_student(students)
            elif choice == "d":
                display_students(students)
            elif choice == "s":
                display_statistics(students)
            elif choice == "f":
                search_student(students)
            else:
                print("Choose A, D, S, F, or type ESC to exit.")
    except ExitRequested:
        print("\nExiting Student Grade Calculator.")
    finally:
        save_students(students)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram interrupted.")
