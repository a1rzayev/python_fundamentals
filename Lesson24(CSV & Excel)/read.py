import csv # library for working with csv

print("\nAll list:")
with open("students.csv", "r") as file: # r(reading), with open(opening with auto-closing)
    reader = csv.reader(file) # reader - function to read csv file

    for row in reader:
        print(row)


    
print("\nList with \'next()\'")
with open("students.csv", "r") as file:
    reader = csv.reader(file)

    next(reader) # skipping current line(first)

    for row in reader:
        print(row)


    
print("\nList with \'utf-8 encoding\'")
with open("students.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)