SUBJECTS = ("English", "Maths", "Computer")


def get_marks(subject):
    while True:
        marks = int(input(f"{subject} marks: "))
        if 0 <= marks <= 100:
            break
        print("Invalid marks, try again")
    return marks


def calculate_result(marks):
    total_marks = sum(marks)
    percentage = round((total_marks / (len(marks) * 100)) * 100, 2)

    if percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    return (total_marks, percentage, grade)


def print_report(name, marks):
    total_marks, percentage, grade = calculate_result(marks)

    if grade == "F":
        result = "Fail"
    else:
        result = "Pass"

    print("Report Card")
    print(f"Name: {name}")
    for i in range(len(SUBJECTS)):
        print(SUBJECTS[i])
        print(marks[i])
    print(f"Total: {total_marks}")
    print(f"Percentage: {percentage}%")
    print(f"Grade: {grade} Result: {result}")


def find_topper(students):
    topper_name = ""
    topper_percentage = 0

    for name, marks in students:
        total_marks, percentage, grade = calculate_result(marks)
        if percentage > topper_percentage:
            topper_percentage = percentage
            topper_name = name

    return (topper_name, topper_percentage)


def main():
    num_students = int(input("How many students? "))
    students = []

    for i in range(num_students):
        name = input(f"Student {i + 1} name: ").title()
        marks = (
            get_marks("English"),
            get_marks("Maths"),
            get_marks("Computer"),
        )
        students.append((name, marks))

    for name, marks in students:
        print_report(name, marks)

    topper_name, topper_percentage = find_topper(students)

    total_percentage = 0
    for name, marks in students:
        total_marks, percentage, grade = calculate_result(marks)
        total_percentage = total_percentage + percentage

    class_average = round(total_percentage / len(students), 2)

    print(f"Topper: {topper_name} ({topper_percentage}%)")
    print(f"Class average: {class_average}%")


main()