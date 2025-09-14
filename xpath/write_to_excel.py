
# import openpyxl
#
# file="C:\\Users\91866\Downloads\myexcel.xlsx"
#
# workbook = openpyxl.load_workbook(file)
# sheet = workbook.active
#
# for r in range(1,8):
#     for c in range(1,10):
#         sheet.cell(r,c).value = "learn python automation"
#
# workbook.save(file)

# -----------------------------------------------

# import openpyxl
#
# file="C:\\Users\91866\Downloads\myexcel.xlsx"
#
# workbook=openpyxl.load_workbook(file)
#
# sheet=workbook.active
#
# sheet.cell(10,13).value="mithilesh"
# sheet.cell(10,14).value="35"
#
# workbook.save(file)

# ------------------------------------------Read-from-Excel---------------------------------------------

# import openpyxl
#
# file = "C:\\Users\91866\Downloads\Project-Management-Sample-Data.xlsx"
# workbook = openpyxl.load_workbook(file)
# sheet = workbook["Project Management Data"]
#
# rows=sheet.max_row
# columns=sheet.max_column
#
# for r in range(7,rows+1):
#     for c in range(1,columns+1):
#         print(sheet.cell(r,c).value,end="         ")
#     print()