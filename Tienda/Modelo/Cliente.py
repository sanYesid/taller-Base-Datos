# models/cliente.py
from Conexion import DBManager

class ClienteModel:
    def __init__(self, db: DBManager):
        self.db = db

    def agregar(self, nombre: str, apellido: str, email: str, compras_total: float):
        cur = self.db.cursor()
        try:
            cur.execute(
                "INSERT INTO clientes (nombre, apellido, email, compras_total) VALUES (?, ?, ?, ?)",
                (nombre, apellido, email, compras_total)
            )
            self.db.commit()
            return cur.lastrowid
        finally:
            cur.close()

    def consultar_todos(self):
        cur = self.db.cursor()
        try:
            cur.execute("SELECT id, nombre, apellido, email, compras_total FROM clientes")
            return cur.fetchall()
        finally:
            cur.close()

    def actualizar(self, idc: int, nombre: str, apellido: str, email: str, compras_total: float):
        cur = self.db.cursor()
        try:
            cur.execute(
                "UPDATE clientes SET nombre=?, apellido=?, email=?, compras_total=? WHERE id=?",
                (nombre, apellido, email, compras_total, idc)
            )
            self.db.commit()
            return cur.rowcount > 0
        finally:
            cur.close()

    def eliminar(self, idc: int):
        cur = self.db.cursor()
        try:
            cur.execute("DELETE FROM clientes WHERE id=?", (idc,))
            self.db.commit()
            return cur.rowcount > 0
        finally:
            cur.close()

    # Reportes
    def valor_total_compras(self):
        cur = self.db.cursor()
        try:
            cur.execute("SELECT SUM(compras_total) as total FROM clientes")
            r = cur.fetchone()
            return r["total"] if r and r["total"] is not None else 0
        finally:
            cur.close()

    def total_por_cliente(self):
        cur = self.db.cursor()
        try:
            cur.execute("SELECT (nombre || ' ' || apellido) as cliente, compras_total FROM clientes")
            return [(r["cliente"], r["compras_total"]) for r in cur.fetchall()]
        finally:
            cur.close()
