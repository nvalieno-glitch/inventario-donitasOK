# ==========================================
# PUNTO DE ENTRADA DEL PROGRAMA
# ==========================================

from services.inventario import (
    crear_tabla,
    registrar_producto,
    ver_productos,
    actualizar_producto,
    eliminar_producto
)

from services.busqueda import buscar_por_id
from services.reportes import reporte_stock_bajo
from views.menu import mostrar_menu


def main():
    # Crear la tabla productos si no existe
    crear_tabla()

    while True:
        mostrar_menu()

        opcion = input(
            "\nSeleccione una opción: "
        )

        if opcion == "1":
            registrar_producto()

        elif opcion == "2":
            ver_productos()

        elif opcion == "3":
            buscar_por_id()

        elif opcion == "4":
            actualizar_producto()

        elif opcion == "5":
            eliminar_producto()

        elif opcion == "6":
            reporte_stock_bajo()

        elif opcion == "0":
            print("Hasta luego.")
            break

        else:
            print("Opción incorrecta.")


if __name__ == "__main__":
    main()
    