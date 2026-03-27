# Student Data Manager

students = {}

# Input data for 5 students
for i in range(5):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    students[name] = marks

# Calculate class average
total = sum(students.values())
average = total / len(students)

# Find topper
topper = max(students, key=students.get)

# Function to assign grade
def grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "D"

print("\n----- Student Results -----")

for name, marks in students.items():
    print(name, "- Marks:", marks, "- Grade:", grade(marks))

print("\nTopper:", topper, "with", students[topper], "marks")
print("Class Average:", average)
