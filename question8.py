import json

student1 = {
    "name": "John",
    "age": 20,
    "city": "Bhopal",
    "marks": 85
}
student2 = {
    "name": "Jane",
    "age": 22,
    "city": "Indore",
    "marks": 90
}   
student3 = {
    "name": "Alice",
    "age": 21,
    "city": "Bhopal",
    "marks": 88
}

students = [student1, student2, student3]   
try:
    with open("students.json", "w") as f:
        json.dump(students, f, indent=4)
    print("Data written to students.json successfully.")
except FileNotFoundError:
    print("File not found.")