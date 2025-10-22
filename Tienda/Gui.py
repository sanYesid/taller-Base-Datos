# gui.py
import tkinter as tk
from tkinter import messagebox, scrolledtext

from Conexion import DBManager
from Modelo.Producto import ProductoModel
from Modelo.Cliente import ClienteModel

class InterfazTienda:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Tienda - CRUD")
        self.root.geometry("900x700")
        self.db = DBManager("tienda.db")           # archivo sqlite
        self.producto_model = ProductoModel(self.db)
        self.cliente_model = ClienteModel(self.db)

        tk.Label(root, text="SISTEMA DE GESTIÓN DE TIENDA", font=("Helvetica", 18, "bold")).pack(pady=12)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Módulo Productos", width=18, command=self.modulo_productos).grid(row=0, column=0, padx=8)
        tk.Button(btn_frame, text="Módulo Clientes", width=18, command=self.modulo_clientes).grid(row=0, column=1, padx=8)
        tk.Button(btn_frame, text="Salir", width=10, command=root.quit).grid(row=0, column=2, padx=8)

    # -------------------- Ventana Productos --------------------
    def modulo_productos(self):
        win = tk.Toplevel(self.root)
        win.title("Módulo Productos")
        win.geometry("760x600")

        # Entradas
        frm = tk.Frame(win, padx=10, pady=10)
        frm.pack(fill="x")

        tk.Label(frm, text="ID (para actualizar/eliminar)").grid(row=0, column=0, sticky="w")
        id_entry = tk.Entry(frm, width=12)
        id_entry.grid(row=0, column=1, sticky="w")

        tk.Label(frm, text="Nombre").grid(row=1, column=0, sticky="w")
        nombre_entry = tk.Entry(frm, width=40); nombre_entry.grid(row=1, column=1, columnspan=2, sticky="w")

        tk.Label(frm, text="Precio").grid(row=2, column=0, sticky="w")
        precio_entry = tk.Entry(frm, width=20); precio_entry.grid(row=2, column=1, sticky="w")

        tk.Label(frm, text="Stock").grid(row=3, column=0, sticky="w")
        stock_entry = tk.Entry(frm, width=20); stock_entry.grid(row=3, column=1, sticky="w")

        tk.Label(frm, text="Categoría").grid(row=4, column=0, sticky="w")
        categoria_entry = tk.Entry(frm, width=30); categoria_entry.grid(row=4, column=1, sticky="w")

        # Resultado / lista
        salida = scrolledtext.ScrolledText(win, height=15)
        salida.pack(padx=10, pady=8, fill="both", expand=True)

        # Botones
        btns = tk.Frame(win)
        btns.pack(pady=6)

        def limpiar_campos():
            id_entry.delete(0, "end")
            nombre_entry.delete(0, "end")
            precio_entry.delete(0, "end")
            stock_entry.delete(0, "end")
            categoria_entry.delete(0, "end")

        def agregar():
            try:
                nombre = nombre_entry.get().strip()
                precio = float(precio_entry.get())
                stock = int(stock_entry.get())
                categoria = categoria_entry.get().strip()
                self.producto_model.agregar(nombre, precio, stock, categoria)
                salida.insert("end", "Producto agregado.\n")
                limpiar_campos()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo agregar: {e}")

        def consultar():
            salida.delete("1.0", "end")
            filas = self.producto_model.consultar_todos()
            for f in filas:
                salida.insert("end", f"ID:{f[0]} | {f[1]} | Precio:{f[2]} | Stock:{f[3]} | Cat:{f[4]}\n")

        def actualizar():
            try:
                idp = int(id_entry.get())
                nombre = nombre_entry.get().strip()
                precio = float(precio_entry.get())
                stock = int(stock_entry.get())
                categoria = categoria_entry.get().strip()
                updated = self.producto_model.actualizar(idp, nombre, precio, stock, categoria)
                if updated:
                    salida.insert("end", f"Producto {idp} actualizado.\n")
                    limpiar_campos()
                else:
                    salida.insert("end", f"No existe producto con ID {idp}.\n")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo actualizar: {e}")

        def eliminar():
            try:
                idp = int(id_entry.get())
                deleted = self.producto_model.eliminar(idp)
                if deleted:
                    salida.insert("end", f"Producto {idp} eliminado.\n")
                    limpiar_campos()
                else:
                    salida.insert("end", f"No existe producto con ID {idp}.\n")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo eliminar: {e}")

        def reporte_valor_inventario():
            total = self.producto_model.valor_total_inventario()
            salida.insert("end", f"Valor total inventario: {total}\n")

        def reporte_por_categoria():
            datos = self.producto_model.valor_por_categoria()
            salida.insert("end", "Valor por categoría:\n")
            for cat, val in datos:
                salida.insert("end", f"  {cat} -> {val}\n")

        def reporte_stock_bajo():
            datos = self.producto_model.productos_stock_bajo(5)
            if not datos:
                salida.insert("end", "No hay productos con stock bajo\n")
            else:
                salida.insert("end", "Productos con stock < 5:\n")
                for f in datos:
                    salida.insert("end", f"  ID:{f[0]} | {f[1]} | Stock:{f[3]}\n")

        tk.Button(btns, text="Agregar", width=12, command=agregar).grid(row=0, column=0, padx=4)
        tk.Button(btns, text="Consultar", width=12, command=consultar).grid(row=0, column=1, padx=4)
        tk.Button(btns, text="Actualizar", width=12, command=actualizar).grid(row=0, column=2, padx=4)
        tk.Button(btns, text="Eliminar", width=12, command=eliminar).grid(row=0, column=3, padx=4)
        tk.Button(btns, text="Valor inventario", width=15, command=reporte_valor_inventario).grid(row=1, column=0, padx=4, pady=6)
        tk.Button(btns, text="Valor por categoría", width=15, command=reporte_por_categoria).grid(row=1, column=1, padx=4, pady=6)
        tk.Button(btns, text="Stock bajo (<5)", width=15, command=reporte_stock_bajo).grid(row=1, column=2, padx=4, pady=6)

    # -------------------- Ventana Clientes --------------------
    def modulo_clientes(self):
        win = tk.Toplevel(self.root)
        win.title("Módulo Clientes")
        win.geometry("760x600")

        frm = tk.Frame(win, padx=10, pady=10)
        frm.pack(fill="x")

        tk.Label(frm, text="ID (para actualizar/eliminar)").grid(row=0, column=0, sticky="w")
        id_entry = tk.Entry(frm, width=12); id_entry.grid(row=0, column=1, sticky="w")

        tk.Label(frm, text="Nombre").grid(row=1, column=0, sticky="w")
        nombre_entry = tk.Entry(frm, width=40); nombre_entry.grid(row=1, column=1, columnspan=2, sticky="w")

        tk.Label(frm, text="Apellido").grid(row=2, column=0, sticky="w")
        apellido_entry = tk.Entry(frm, width=40); apellido_entry.grid(row=2, column=1, columnspan=2, sticky="w")

        tk.Label(frm, text="Email").grid(row=3, column=0, sticky="w")
        email_entry = tk.Entry(frm, width=40); email_entry.grid(row=3, column=1, columnspan=2, sticky="w")

        tk.Label(frm, text="Historial (valor total compras)").grid(row=4, column=0, sticky="w")
        historial_entry = tk.Entry(frm, width=20); historial_entry.grid(row=4, column=1, sticky="w")

        salida = scrolledtext.ScrolledText(win, height=15)
        salida.pack(padx=10, pady=8, fill="both", expand=True)

        def limpiar():
            id_entry.delete(0, "end")
            nombre_entry.delete(0, "end")
            apellido_entry.delete(0, "end")
            email_entry.delete(0, "end")
            historial_entry.delete(0, "end")

        def agregar():
            try:
                nombre = nombre_entry.get().strip()
                apellido = apellido_entry.get().strip()
                email = email_entry.get().strip()
                historial = float(historial_entry.get() or 0)
                self.cliente_model.agregar(nombre, apellido, email, historial)
                salida.insert("end", "Cliente agregado.\n")
                limpiar()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo agregar: {e}")

        def consultar():
            salida.delete("1.0", "end")
            for c in self.cliente_model.consultar_todos():
                salida.insert("end", f"ID:{c[0]} | {c[1]} {c[2]} | Email:{c[3]} | Compras:{c[4]}\n")

        def actualizar():
            try:
                idc = int(id_entry.get())
                nombre = nombre_entry.get().strip()
                apellido = apellido_entry.get().strip()
                email = email_entry.get().strip()
                historial = float(historial_entry.get() or 0)
                ok = self.cliente_model.actualizar(idc, nombre, apellido, email, historial)
                if ok:
                    salida.insert("end", f"Cliente {idc} actualizado.\n")
                    limpiar()
                else:
                    salida.insert("end", f"No existe cliente {idc}\n")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo actualizar: {e}")

        def eliminar():
            try:
                idc = int(id_entry.get())
                ok = self.cliente_model.eliminar(idc)
                if ok:
                    salida.insert("end", f"Cliente {idc} eliminado.\n")
                    limpiar()
                else:
                    salida.insert("end", f"No existe cliente {idc}\n")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo eliminar: {e}")

        def total_compras():
            total = self.cliente_model.valor_total_compras()
            salida.insert("end", f"Valor total de compras (todos clientes): {total}\n")

        def total_por_cliente():
            datos = self.cliente_model.total_por_cliente()
            salida.insert("end", "Total compras por cliente:\n")
            for nombre, total in datos:
                salida.insert("end", f"  {nombre} -> {total}\n")

        btns = tk.Frame(win); btns.pack(pady=6)
        tk.Button(btns, text="Agregar", width=12, command=agregar).grid(row=0, column=0, padx=4)
        tk.Button(btns, text="Consultar", width=12, command=consultar).grid(row=0, column=1, padx=4)
        tk.Button(btns, text="Actualizar", width=12, command=actualizar).grid(row=0, column=2, padx=4)
        tk.Button(btns, text="Eliminar", width=12, command=eliminar).grid(row=0, column=3, padx=4)
        tk.Button(btns, text="Valor total compras", width=15, command=total_compras).grid(row=1, column=0, padx=4, pady=6)
        tk.Button(btns, text="Total por cliente", width=15, command=total_por_cliente).grid(row=1, column=1, padx=4, pady=6)

if __name__ == "__main__":
    root = tk.Tk()
    app = InterfazTienda(root)
    root.mainloop()
