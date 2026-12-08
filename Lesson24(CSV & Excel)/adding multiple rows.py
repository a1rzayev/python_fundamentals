from openpyxl import Workbook

workbook = Workbook()
sheet = workbook.active

sheet.append(["Name", "Age", "Grade"]) # adding(append) "a"

sheet.append(["Ali", 20, 85])
sheet.append(["Muradkhan", 16, 99])
sheet.append(["Fuad", 17, 92])

workbook.save("students.xslx")