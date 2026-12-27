import openpyxl



# this function is create for the ger or return the maximum row count in the Excel sheet

def get_row_count(file_path, sheet_name):

    excel_file = openpyxl.load_workbook(file_path)
    sheet = excel_file[sheet_name]
    return sheet.max_row

def read_data(file_path, sheet_name, row_num , col_name):
    excel_file = openpyxl.load_workbook(file_path)
    sheet = excel_file[sheet_name]
    return sheet.cell(row=row_num, column=col_name).value


def write_data(file_path, sheet_name, row_num , col_name, data):
    excel_file = openpyxl.load_workbook(file_path)
    sheet = excel_file[sheet_name]
    sheet.cell(row=row_num, column=col_name).value = data
    excel_file.save(file_path)
    excel_file.close()



