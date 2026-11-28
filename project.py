# Student Management System

# Variables
college = "ABC College"
student_name = "Anil"
age = 22
marks = 85

# List
students = ["Anil", "Rahul", "Kiran"]

# Set
subjects = {"Python", "AI", "Python", "SQL"}

# Tuple
student_details = ("Anil", 22, "B.Com")

# Dictionary
student = {
    "name": student_name,
    "age": age,
    "marks": marks,
    "college": college
}

# Print
print("STUDENT MANAGEMENT SYSTEM")
print("-------------------------")

print("College:", college)
print("Students:", students)
print("Subjects:", subjects)
print("Student Details:", student_details)
print("Student Information:", student)

# If-else condition
if student["marks"]>= 35:
    print("Result: Pass")
else:
    print("Result: Fail")
