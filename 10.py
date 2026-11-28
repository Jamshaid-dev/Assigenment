def filter_passed(students, pass_mark=50):
   
    passed_students = [student for student in students if student['score'] >= pass_mark]
    return passed_students
print(filter_passed([{'name': 'Alice', 'score': 75}, {'name': 'Bob', 'score': 45}, {'name': 'Charlie', 'score': 60}]))