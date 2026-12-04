# ==========================================
# VALIDACIONES DE ENTRADA
# ==========================================

def pedir_texto(mensaje, obligatorio=True):

    while True:

        texto = input(f"{mensaje}: ").strip()

        if obligatorio and texto == "":

            print("No puede quedar vacío.")

        else:

            return texto


def pedir_entero(mensaje):

    while True:

        try:

            numero = int(input(f"{mensaje}: "))

            if numero < 0:

                print("No puede ser negativo.")

            else:

                return numero

        except ValueError:

            print("Ingrese un número válido.")


def pedir_decimal(mensaje):

    while True:

        try:

            numero = float(
                input(f"{mensaje}: ").replace(",", ".")
            )

            if numero < 0:

                print("No puede ser negativo.")

            else:

                return numero

        except ValueError:

            print("Ingrese un importe válido.")