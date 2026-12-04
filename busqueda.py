from database.conexion import ejecutar_consulta
from utils.validaciones import pedir_entero


def buscar_por_id():

    id_producto = pedir_entero(
        "Ingrese el ID"
    )

    sql = """
    SELECT *
    FROM productos
    WHERE id=?
    """

    resultado = ejecutar_consulta(
        sql,
        (id_producto,),
        traer_datos=True
    )

    if resultado:
        print(resultado[0])
    else:
        print("Producto no encontrado.")