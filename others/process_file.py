import xlsxwriter

with open('file.txt', mode = 'r', encoding="utf-8") as f:
    print(lines := f.readlines())

# Create an new Excel file and add a worksheet.
    workbook = xlsxwriter.Workbook("demo.xlsx")
    worksheet = workbook.add_worksheet()

    row = column = 0
    for line in lines:
        worksheet.write(row, column, line)
        row += 1

    workbook.close()