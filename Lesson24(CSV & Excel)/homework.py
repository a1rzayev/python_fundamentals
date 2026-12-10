from openpyxl import Workbook, load_workbook


FILE = "student-grades.xlsx"


def create_file():
    wb = Workbook()
    ws = wb.active
    ws.append(["Ali", "Mammadov", 2004, 88.5])

    wb.save(FILE)



def read_data():
    wb = load_workbook(FILE).active
    ws = wb.active
    for row in ws.iter_rows(values_only=True):
            print(row)



def change_data(cell_index, new_value):
    wb = load_workbook(FILE)
    wb.active[cell_index] = new_value
    wb.save(FILE)





    create_file()
    change_data("D2", 96.0)
    read_data()
    print("Top student:", 96)