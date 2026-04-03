import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

EXCEL_PATH = os.getenv("EXCEL_PATH", r"C:\agenda\ventas\inventario_prendas.xlsx")

# Conectamos ahora a un archivo local de SQLite
DB_URI = "sqlite:///prueba.db"

def load_excel_to_db():
    if not os.path.exists(EXCEL_PATH):
        print(f"ERROR: No se encontró el Excel en {EXCEL_PATH}.")
        print("Por favor verifica que exista antes de importar los datos.")
        return

    engine = create_engine(DB_URI)
    
    try:
        print(f"Leyendo archivo Excel: {EXCEL_PATH}...")
        df = pd.read_excel(EXCEL_PATH)
        
        # Limpiar los nombres de las columnas para evitar errores de base de datos
        df.columns = [str(c).lower().replace(' ', '_').replace('-', '_') for c in df.columns]
        
        # Escribir la data en nuestro archivo SQLite local `prueba.db`
        print("Escribiendo datos en la base de datos SQlLite 'prueba.db' bajo la tabla 'inventario'...")
        df.to_sql("inventario", engine, if_exists="replace", index=False)
        
        print("¡ÉXITO! Los datos del Excel se han importado. Tu DB está lista y configurada.")
    except Exception as e:
        print(f"Error cargando los datos a la base: {e}")
        print("\n=> TIP: Si creaste el Excel con 'Clic Derecho > Nuevo', ábrelo en Excel real, escríbele algunos productos a tu tabla y guárdalo.")

if __name__ == "__main__":
    load_excel_to_db()
