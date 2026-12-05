
students = [
    {"name": "Anu", "marks": 85},
    {"name": "Bala", "marks": 45},
    {"name": "Kaviya", "marks": 70},
    {"name": "Ravi", "marks": 30}
]
print("Student Classification Results")
for student in students:
    if student["marks"] >= 50:
        result = "Pass"
    else:
        result = "Fail"

    print(student["name"], "-", student["marks"], "-", result)
