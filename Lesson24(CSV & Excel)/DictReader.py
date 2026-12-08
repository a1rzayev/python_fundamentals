import csv

with open("students.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file) # Dictionary Reader

    for student in reader:
        print(student) # represent every column as a dictionary