# ==========================================
# CRUD DE PRODUCTOS
# ==========================================

from database.conexion import ejecutar_consulta
from utils.validaciones import *

# ------------------------------------------
# SABORES DISPONIBLES
# ------------------------------------------

SABORES = {
    "1": {"nombre": "Chocolate", "precio": 1500},
    "2": {"nombre": "Vainilla", "precio": 1300},
    "3": {"nombre": "Frutilla", "precio": 1400}
}

# ------------------------------------------
# CREAR TABLA
# ------------------------------------------

def crear_tabla():

    sql = """
    CREATE TABLE IF NOT EXISTS productos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        descripcion TEXT,
        cantidad INTEGER NOT NULL,
        precio REAL NOT NULL,
        categoria TEXT
    )
    """

    ejecutar_consulta(sql)


# ------------------------------------------
# REGISTRAR PRODUCTO
# ------------------------------------------

def registrar_producto():

    print("\nREGISTRAR DONITA")

    print("\n=== SABORES DISPONIBLES ===")
    print("1. Chocolate ($1500)")
    print("2. Vainilla ($1300)")
    print("3. Frutilla ($1400)")

    opcion = input("\nSeleccione un sabor: ")

    if opcion not in SABORES:
        print("Opción inválida.")
        return

    nombre = SABORES[opcion]["nombre"]
    precio = SABORES[opcion]["precio"]

    descripcion = pedir_texto(
        "Descripción",
        obligatorio=False
    )

    cantidad = pedir_entero("Cantidad")

    categoria = "Donitas"

    sql = """
    INSERT INTO productos
    (
        nombre,
        descripcion,
        cantidad,
        precio,
        categoria
    )
    VALUES (?,?,?,?,?)
    """

    ejecutar_consulta(
        sql,
        (
            nombre,
            descripcion,
            cantidad,
            precio,
            categoria
        )
    )

    print("Producto registrado correctamente.")


# ------------------------------------------
# LISTAR PRODUCTOS
# ------------------------------------------

def ver_productos():

    sql = """
    SELECT * FROM productos
    """

    productos = ejecutar_consulta(
        sql,
        traer_datos=True
    )

    if not productos:
        print("No hay productos.")
        return

    print()

    for producto in productos:
        print(producto)


# ------------------------------------------
# ACTUALIZAR PRODUCTO
# ------------------------------------------

def actualizar_producto():

    id_producto = pedir_entero(
        "ID a actualizar"
    )

    print("\n=== SABORES DISPONIBLES ===")
    print("1. Chocolate ($1500)")
    print("2. Vainilla ($1300)")
    print("3. Frutilla ($1400)")

    opcion = input(
        "\nSeleccione el nuevo sabor: "
    )

    if opcion not in SABORES:
        print("Opción inválida.")
        return

    nombre = SABORES[opcion]["nombre"]
    precio = SABORES[opcion]["precio"]

    descripcion = pedir_texto(
        "Descripción",
        obligatorio=False
    )

    cantidad = pedir_entero(
        "Cantidad"
    )

    categoria = "Donitas"

    sql = """
    UPDATE productos
    SET nombre=?,
        descripcion=?,
        cantidad=?,
        precio=?,
        categoria=?
    WHERE id=?
    """

    ejecutar_consulta(
        sql,
        (
            nombre,
            descripcion,
            cantidad,
            precio,
            categoria,
            id_producto
        )
    )

    print("Producto actualizado.")


# ------------------------------------------
# ELIMINAR PRODUCTO
# ------------------------------------------

def eliminar_producto():

    id_producto = pedir_entero(
        "ID a eliminar"
    )

    sql = """
    DELETE FROM productos
    WHERE id=?
    """

    ejecutar_consulta(
        sql,
        (id_producto,)
    )

    print("Producto eliminado.")