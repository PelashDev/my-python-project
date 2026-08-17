#Result Processing System
students = int(input("Enter number of students: "))

highest_name = ""
highest_average = 0
total_average = 0

for i in range(students):
    print("\nStudent", i + 1)

    name = input("Enter student name: ")
    math = float(input("Enter Mathematics score: "))
    english = float(input("Enter English score: "))
    computer = float(input("Enter Computer Studies score: "))

    total = math + english + computer
    average = total / 3

    if average >= 70:
        grade = "A"
        result = "Pass"
    elif average >= 60:
        grade = "B"
        result = "Pass"
    elif average >= 50:
        grade = "C"
        result = "Pass"
    elif average >= 45:
        grade = "D"
        result = "Pass"
    elif average >= 40:
        grade = "E"
        result = "Pass"
    else:
        grade = "F"
        result = "Fail"

    print("\nName:", name)
    print("Total:", total)
    print("Average:", average)
    print("Grade:", grade)
    print("Result:", result)

    total_average += average

    if average > highest_average:
        highest_average = average
        highest_name = name

class_average = total_average / students

print("\n----- CLASS SUMMARY -----")
print("Highest-performing student:", highest_name)
print("Highest average:", highest_average)
print("Class average:", class_average)