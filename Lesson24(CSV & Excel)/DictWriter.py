import csv

students = [
    {"name": "Ali", "age": 20, "grade": 85},
    {"name": "Muradkhan", "age": 16, "grade": 99},
    {"name": "Fuad", "age": 17, "grade": 92}
]


with open("students.csv", "w", newline="", encoding="utf-8") as file:
    column_names = ["name", "age", "grade"]
    writer = csv.DictWriter(file, column_names)
    writer.writeheader() # writes the header(row of column_names)
    writer.writerows(students) # writes several rows(list of dictionaries)