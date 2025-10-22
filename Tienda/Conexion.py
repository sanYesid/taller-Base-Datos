# db_manager.py
import sqlite3
from sqlite3 import Connection

class DBManager:
    def __init__(self, filename="tienda.db"):
        self.filename = filename
        self.conn = sqlite3.connect(self.filename)
        # Para devolver filas como tuplas normales:
        self.conn.row_factory = sqlite3.Row
        self._crear_tablas()

    def _crear_tablas(self):
        c = self.conn.cursor()
        # tabla productos
        c.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                precio REAL NOT NULL DEFAULT 0,
                stock INTEGER NOT NULL DEFAULT 0,
                categoria TEXT
            )
        """)
        # tabla clientes
        c.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                apellido TEXT,
                email TEXT,
                compras_total REAL NOT NULL DEFAULT 0
            )
        """)
        self.conn.commit()
        c.close()

    def cursor(self):
        return self.conn.cursor()

    def commit(self):
        self.conn.commit()

    def close(self):
        self.conn.close()
