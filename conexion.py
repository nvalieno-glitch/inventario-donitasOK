# ==========================================
# CONEXION Y CONSULTAS A SQLITE
# ==========================================


import sqlite3
from config import RUTA_DB


def ejecutar_consulta(sql, parametros=(), traer_datos=False):
    """
    Ejecuta consultas SQL.

    Parámetros:
        sql: consulta SQL.
        parametros: valores para la consulta.
        traer_datos: True para SELECT.

    Retorna:
        Datos obtenidos o cantidad de filas afectadas.
    """

    conexion = sqlite3.connect(RUTA_DB)

    try:
        cursor = conexion.cursor()
        cursor.execute(sql, parametros)

        if traer_datos:
            return cursor.fetchall()

        conexion.commit()
        return cursor.rowcount

    except sqlite3.Error as error:
        print(f"Error SQLite: {error}")
        return [] if traer_datos else 0

    finally:
        conexion.close()


def crear_tabla_donitas():
    """
    Crea la tabla donitas si no existe.
    """

    sql = """
    CREATE TABLE IF NOT EXISTS donitas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        descripcion TEXT,
        cantidad INTEGER NOT NULL,
        precio REAL NOT NULL,
        categoria TEXT NOT NULL
    )
    """

    ejecutar_consulta(sql)