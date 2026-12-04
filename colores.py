# ==========================================
# CONFIGURACION DE COLORAMA
# ==========================================

try:

    from colorama import Fore, Style, init

    init(autoreset=True)

    VERDE = Fore.GREEN
    ROJO = Fore.RED
    AMARILLO = Fore.YELLOW
    CIAN = Fore.CYAN
    MAGENTA = Fore.MAGENTA
    NEGRITA = Style.BRIGHT

except ImportError:

    VERDE = ""
    ROJO = ""
    AMARILLO = ""
    CIAN = ""
    MAGENTA = ""
    NEGRITA = ""