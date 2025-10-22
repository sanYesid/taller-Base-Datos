# models/producto.py
from Conexion import DBManager

class ProductoModel:
    def __init__(self, db: DBManager):
        self.db = db

    def agregar(self, nombre: str, precio: float, stock: int, categoria: str):
        cur = self.db.cursor()
        try:
            cur.execute(
                "INSERT INTO productos (nombre, precio, stock, categoria) VALUES (?, ?, ?, ?)",
                (nombre, precio, stock, categoria)
            )
            self.db.commit()
            return cur.lastrowid
        finally:
            cur.close()

    def consultar_todos(self):
        cur = self.db.cursor()
        try:
            cur.execute("SELECT id, nombre, precio, stock, categoria FROM productos")
            return cur.fetchall()
        finally:
            cur.close()

    def actualizar(self, idp: int, nombre: str, precio: float, stock: int, categoria: str):
        cur = self.db.cursor()
        try:
            cur.execute(
                "UPDATE productos SET nombre=?, precio=?, stock=?, categoria=? WHERE id=?",
                (nombre, precio, stock, categoria, idp)
            )
            self.db.commit()
            return cur.rowcount > 0
        finally:
            cur.close()

    def eliminar(self, idp: int):
        cur = self.db.cursor()
        try:
            cur.execute("DELETE FROM productos WHERE id=?", (idp,))
            self.db.commit()
            return cur.rowcount > 0
        finally:
            cur.close()

    # Reportes
    def valor_total_inventario(self):
        cur = self.db.cursor()
        try:
            cur.execute("SELECT SUM(precio * stock) as total FROM productos")
            r = cur.fetchone()
            return r["total"] if r and r["total"] is not None else 0
        finally:
            cur.close()

    def valor_por_categoria(self):
        cur = self.db.cursor()
        try:
            cur.execute("SELECT categoria, SUM(precio * stock) as valor FROM productos GROUP BY categoria")
            return [(r["categoria"], r["valor"]) for r in cur.fetchall()]
        finally:
            cur.close()

    def productos_stock_bajo(self, limite=5):
        cur = self.db.cursor()
        try:
            cur.execute("SELECT id, nombre, precio, stock, categoria FROM productos WHERE stock < ?", (limite,))
            return cur.fetchall()
        finally:
            cur.close()
