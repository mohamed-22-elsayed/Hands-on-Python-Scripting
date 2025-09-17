import openpyxl 

def read_excel(file_path, sheet_name, cell_range=None, row=None):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]
    data = []
    if cell_range:
        rows = sheet[cell_range]
    else:
        rows = sheet.iter_rows(values_only=True)
    for row in rows:
        data.append(row)
    return data

def write_excel(file_path, sheet_name, cell_range=None, row=None, data=None):
    try:
        workbook = openpyxl.load_workbook(file_path)
        if sheet_name in workbook.sheetnames:
            sheet = workbook[sheet_name]
        else:
            sheet = workbook.create_sheet(title=sheet_name)
    except FileNotFoundError:
        workbook = openpyxl.Workbook()
        sheet = workbook.active
        sheet.title = sheet_name
    if data:
        for row in data:
            sheet.append(row)
    workbook.save(file_path)

action = input("Do you want to read or write? (read/write): ").strip().lower()

if action == "read":
    file_demo = input("Enter the file path: ")
    workbook = openpyxl.load_workbook(file_demo)
    print("Available sheets:", workbook.sheetnames)
    sheet_demo = input("Enter the sheet name: ")
    try:
        data = read_excel(file_demo, sheet_demo)
        print("Data read from Excel:")
        for row in data:
            print(row)
    except Exception as e:
        print(f"Error reading Excel file: {e}")

elif action == "write":
    file_demo = input("Enter the file path: ")
    sheet_demo = input("Enter the sheet name: ")
    rows_count = int(input("How many rows do you want to enter? "))
    cols_count = int(input("How many columns in each row? "))
    new_data = []
    for i in range(rows_count):
        row_data = []
        for j in range(cols_count):
            value = input(f"Enter value for row {i+1}, column {j+1}: ")
            row_data.append(value)
        new_data.append(row_data)
    try:
        write_excel(file_demo, sheet_demo, data=new_data)
        print(f"Data written to {file_demo} successfully.")
    except Exception as e:
        print(f"Error writing to Excel file: {e}")
else:
    print("Invalid choice. Please enter 'read' or 'write'.")