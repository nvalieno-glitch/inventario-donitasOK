# ==========================================
# SISTEMA DE REGISTRO DE EVENTOS
# ==========================================

import os

from datetime import datetime

from config import CARPETA_LOGS
from config import RUTA_LOG

os.makedirs(CARPETA_LOGS, exist_ok=True)


def registrar_log(nivel, mensaje):
    """
    Guarda eventos del sistema.
    """

    fecha = datetime.now().strftime(
        "%d/%m/%Y %H:%M:%S"
    )

    with open(
        RUTA_LOG,
        "a",
        encoding="utf-8"
    ) as archivo:

        archivo.write(
            f"{fecha} | {nivel} | {mensaje}\n"
        )