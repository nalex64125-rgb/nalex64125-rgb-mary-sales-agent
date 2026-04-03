from openpyxl import load_workbook
import os

EXCEL_PATH = r"C:\agenda\ventas\inventario_prendas.xlsx"
if os.path.exists(EXCEL_PATH):
    try:
        wb = load_workbook(EXCEL_PATH)
        print(f"Sheets: {wb.sheetnames}")
    except Exception as e:
        print(f"Error: {e}")
else:
    print("File not found")
