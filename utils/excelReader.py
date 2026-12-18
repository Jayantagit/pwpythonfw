import openpyxl

def loadWorkbook(file_path,sheet_name):   
    workbook = openpyxl.load_workbook(file_path)
    sheet=workbook[sheet_name]
    l1 = []
    for row in sheet.iter_rows(values_only=True):
        l1.append(row)
    return l1
def writeWorkbook(file_path,sheet_name,data):   
    workbook = openpyxl.load_workbook(file_path)
    sheet=workbook[sheet_name]
    sheet.append(data)
    workbook.save(file_path)