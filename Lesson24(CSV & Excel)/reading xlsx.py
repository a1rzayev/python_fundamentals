from openpyxl import load_workbook

workbook = load_workbook("students.xlsx") # opens existing Excel file
sheet = workbook.active

# iter_rows iterating through rows
for row in sheet.iter_rows(values_only=True): #values_only returns cell values instead of cell object
    print(row)

print(workbook)


class A:
    def __init__(self, something):
        self.something = something

a = A("Hello")

print(a)
print(a.something)