def average(*marks):
        if len(marks) == 0:
            return 0
        else:
            return sum(marks) / len(marks)
print(average(80, 90, 70)) 
