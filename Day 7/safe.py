
import sqlite3
connection = sqlite3.connect("students.db")
cursor = connection.cursor()
name = input("Enter student name: ")
cursor.execute(
    "SELECT * FROM students WHERE name = ?",
    (name,)
)
students = cursor.fetchall()
if students:
    for student in students:
        print(student)
else:
    print("Student not found")
connection.close()
