# servicios/inventario.py
from modelos.producto import Producto


class Inventario:
    """
    Inventario con persistencia en archivo inventario.txt (formato CSV con ';').

    - Al iniciar: carga automáticamente el archivo.
    - Al agregar/actualizar/eliminar: guarda automáticamente los cambios.
    - Maneja excepciones: FileNotFoundError, PermissionError, OSError.
    - Tolera archivo "corrupto": ignora líneas inválidas y avisa.
    """

    def __init__(self, ruta_archivo: str = "inventario.txt"):
        self.ruta_archivo = ruta_archivo
        self.productos = {}  # id_producto(str) -> Producto
        self._cargar_desde_archivo()

    # ---------------------------
    # Persistencia en archivo
    # ---------------------------
    def _cargar_desde_archivo(self):
        """
        Carga productos desde inventario.txt.
        Si no existe, lo crea vacío.
        Si hay líneas corruptas, las ignora y lo notifica.
        """
        try:
            with open(self.ruta_archivo, "r", encoding="utf-8") as f:
                self.productos.clear()
                corruptas = 0

                for linea in f:
                    linea = linea.strip()
                    if not linea:
                        continue

                    partes = linea.split(";")
                    # Esperamos: id;nombre;cantidad;precio
                    if len(partes) != 4:
                        corruptas += 1
                        continue

                    pid, nombre, cantidad_str, precio_str = partes
                    try:
                        cantidad = int(cantidad_str)
                        precio = float(precio_str)
                    except ValueError:
                        corruptas += 1
                        continue

                    # Creamos Producto usando tu constructor (con atributos privados)
                    self.productos[pid] = Producto(pid, nombre, cantidad, precio)

                if corruptas > 0:
                    print(f"⚠️ Inventario cargado, pero se ignoraron {corruptas} línea(s) corrupta(s).")
                else:
                    print("📁 Inventario cargado correctamente desde el archivo.")

        except FileNotFoundError:
            # Si no existe, lo creamos vacío
            try:
                with open(self.ruta_archivo, "w", encoding="utf-8") as f:
                    pass
                print("📁 El archivo no existía. Se creó inventario.txt vacío.")
            except PermissionError:
                print("❌ ERROR: No hay permisos para crear el archivo inventario.txt.")
            except OSError as e:
                print(f"❌ ERROR inesperado al crear el archivo: {e}")

        except PermissionError:
            print("❌ ERROR: No hay permisos para leer inventario.txt.")
        except OSError as e:
            print(f"❌ ERROR inesperado al leer el archivo: {e}")

    def _guardar_a_archivo(self) -> bool:
        """
        Guarda TODO el inventario reescribiendo inventario.txt.
        Retorna True si pudo guardar, False si falló.
        """
        try:
            with open(self.ruta_archivo, "w", encoding="utf-8") as f:
                for p in self.productos.values():
                    # Usamos getters por encapsulamiento
                    f.write(
                        f"{p.get_id()};{p.get_nombre()};{p.get_cantidad()};{p.get_precio()}\n"
                    )
            return True

        except PermissionError:
            print("❌ ERROR: No hay permisos para escribir en inventario.txt.")
            return False
        except OSError as e:
            print(f"❌ ERROR inesperado al escribir el archivo: {e}")
            return False

    # ---------------------------
    # Operaciones del inventario
    # ---------------------------
    def agregar_producto(self, producto: Producto):
        """
        Agrega un producto y lo persiste en archivo.
        Si falla la escritura, revierte el cambio en memoria.
        """
        pid = producto.get_id()

        if pid in self.productos:
            print("❌ Ya existe un producto con ese ID.")
            return

        self.productos[pid] = producto

        if self._guardar_a_archivo():
            print("✅ Producto añadido y guardado en inventario.txt correctamente.")
        else:
            del self.productos[pid]
            print("❌ No se pudo guardar en archivo. Operación revertida.")

    def eliminar_producto(self, id_producto: str):
        """
        Elimina un producto y lo persiste en archivo.
        Si falla la escritura, revierte el cambio.
        """
        if id_producto not in self.productos:
            print("❌ No existe un producto con ese ID.")
            return

        respaldo = self.productos[id_producto]
        del self.productos[id_producto]

        if self._guardar_a_archivo():
            print("✅ Producto eliminado y cambios guardados en inventario.txt.")
        else:
            self.productos[id_producto] = respaldo
            print("❌ No se pudo guardar en archivo. Operación revertida.")

    def actualizar_producto(self, id_producto: str, cantidad=None, precio=None):
        """
        Actualiza cantidad y/o precio y guarda en archivo.
        Si falla la escritura, revierte a los valores anteriores.
        """
        if id_producto not in self.productos:
            print("❌ No existe un producto con ese ID.")
            return

        producto = self.productos[id_producto]

        # Respaldo usando getters
        cantidad_anterior = producto.get_cantidad()
        precio_anterior = producto.get_precio()

        # Cambios usando setters (con validación)
        if cantidad is not None:
            producto.set_cantidad(cantidad)
        if precio is not None:
            producto.set_precio(precio)

        if self._guardar_a_archivo():
            print("✅ Producto actualizado y cambios guardados en inventario.txt.")
        else:
            # Revertimos usando setters
            producto.set_cantidad(cantidad_anterior)
            producto.set_precio(precio_anterior)
            print("❌ No se pudo guardar en archivo. Operación revertida.")

    def buscar_por_nombre(self, nombre: str):
        """
        Busca productos cuyo nombre contenga el texto indicado (no sensible a mayúsculas).
        """
        nombre = nombre.lower().strip()
        resultados = []
        for p in self.productos.values():
            if nombre in p.get_nombre().lower():
                resultados.append(p)
        return resultados

    def mostrar_inventario(self):
        """
        Muestra todo el inventario en consola.
        """
        if not self.productos:
            print("📦 Inventario vacío.")
            return

        print("\nID | NOMBRE | CANTIDAD | PRECIO")
        for p in self.productos.values():
            print(f"{p.get_id()} | {p.get_nombre()} | {p.get_cantidad()} | {p.get_precio()}")