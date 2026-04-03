import sqlite3

def populate_sample():
    conn = sqlite3.connect('prueba.db')
    c = conn.cursor()
    
    # Crear tabla si no existe
    c.execute('''
        CREATE TABLE IF NOT EXISTS inventario (
            id INTEGER PRIMARY KEY,
            nombre TEXT,
            categoria TEXT,
            precio REAL,
            stock INTEGER,
            descripcion TEXT
        )
    ''')
    
    # Datos de ejemplo de lujo
    prendas = [
        ('Collar de Perlas Sophia', 'Joyas', 120.00, 5, 'Perlas cultivadas con broche de oro de 18k'),
        ('Reloj Minimal Silver', 'Relojes', 250.00, 3, 'Acero inoxidable premium con cristal de zafiro'),
        ('Anillo Diamante Eterno', 'Anillos', 450.00, 2, 'Diamante de 0.5 quilates en banda de platino'),
        ('Brazalete Aurelia', 'Pulseras', 85.00, 10, 'Diseño entrelazado chapado en oro rosa'),
        ('Aros de Cristal Luna', 'Aretes', 65.00, 15, 'Cristal de Swarovski con base de plata esterlina')
    ]
    
    c.executemany('INSERT INTO inventario (nombre, categoria, precio, stock, descripcion) VALUES (?, ?, ?, ?, ?)', prendas)
    conn.commit()
    conn.close()
    print("Base de datos de muestra poblada con éxito.")

if __name__ == "__main__":
    populate_sample()
