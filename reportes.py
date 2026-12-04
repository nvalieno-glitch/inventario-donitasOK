# ==========================================
# REPORTES DEL SISTEMA
# ==========================================

from database.conexion import ejecutar_consulta
from utils.validaciones import pedir_entero


def reporte_stock_bajo():

    limite = pedir_entero(
        "Stock mínimo"
    )

    sql = """
    SELECT *
    FROM productos
    WHERE cantidad <= ?
    """

    productos = ejecutar_consulta(
        sql,
        (limite,),
        True
    )

    if not productos:

        print("No existen productos.")
        return

    print("\nPRODUCTOS CON BAJO STOCK\n")

    for producto in productos:

        print(producto)