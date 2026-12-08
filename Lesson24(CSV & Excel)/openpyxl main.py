# CSV - Comma-Separated Values
# XLSX - Excel format(formulas, worksheets, cell styles and etc...)

from openpyxl import Workbook

workbook = Workbook() # create excel workbook
sheet = workbook.active # get the active worksheet(default - Sheet1)
sheet.title = "Students" # change title of worksheet

sheet["A1"] = "Name"
sheet["B1"] = "Age"
sheet["C1"] = "Grade"

sheet["A2"] = "Ali"
sheet["B2"] = 20
sheet["C2"] = 85

sheet["C2"] = 87 # updating

workbook.save("students.xlsx") # saves the file