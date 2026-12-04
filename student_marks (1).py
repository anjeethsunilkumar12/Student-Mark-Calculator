# Student Marks Calculator
# Calculates total, average, and grade for three subjects.

mathematics = float(input("Enter Mathematics marks: "))
python = float(input("Enter Python marks: "))
chemistry = float(input("Enter Chemistry marks: "))

total = mathematics + python + chemistry
average = total / 3

if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

print("\n----- STUDENT RESULT -----")
print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Grade:", grade)
