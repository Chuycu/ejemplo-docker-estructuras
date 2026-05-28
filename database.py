import sqlite3
import pandas as pd
from datetime import datetime

class OrderDatabase:
    def __init__(self, db_name="orders.db"):
        self.db_name = db_name
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_name)
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY,
                orden TEXT NOT NULL,
                estado TEXT NOT NULL,
                fecha TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()

    def agregar_orden(self, descripcion: str):
        conn = sqlite3.connect(self.db_name)
        c = conn.cursor()
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        c.execute("INSERT INTO orders (orden, estado, fecha) VALUES (?, 'Pendiente', ?)",
                  (descripcion, fecha))
        conn.commit()
        conn.close()

    def obtener_pendientes(self):
        conn = sqlite3.connect(self.db_name)
        df = pd.read_sql("SELECT * FROM orders WHERE estado = 'Pendiente' ORDER BY id", conn)
        conn.close()
        return df

    def procesar_orden(self, orden_id: int):
        conn = sqlite3.connect(self.db_name)
        c = conn.cursor()
        c.execute("UPDATE orders SET estado = 'Procesada' WHERE id = ?", (orden_id,))
        conn.commit()
        conn.close()

    def obtener_historial(self):
        conn = sqlite3.connect(self.db_name)
        df = pd.read_sql("SELECT * FROM orders ORDER BY fecha DESC", conn)
        conn.close()
        return df