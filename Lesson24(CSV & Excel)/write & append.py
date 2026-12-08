import csv

students = [
    ["Ali", 20, 85],
    ["Muradkhan", 16, 99],
    ["Fuad", 17, 92]
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "age", "grade"]) # adding only 1 row
    writer.writerows(students) # adding several rows


with open("students.csv", "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Amir", 18, 88])