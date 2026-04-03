import pandas as pd
import os

EXCEL_PATH = r"C:\agenda\ventas\inventario_prendas.xlsx"
if os.path.exists(EXCEL_PATH):
    try:
        xl = pd.ExcelFile(EXCEL_PATH)
        print(f"Sheets: {xl.sheet_names}")
    except Exception as e:
        print(f"Error: {e}")
else:
    print("File not found")
