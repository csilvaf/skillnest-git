import os

class ConfiguracionIncompleta(Exception):
    pass

def entorno():
    return os.environ.get("ENTORNO", "desarrollo")

def modelo_configurado():
    return bool(os.environ.get("GEMINI_API_KEY"))

def clave_modelo():
    clave = os.environ.get("GEMINI_API_KEY")
    if not clave:
        raise ConfiguracionIncompleta("Falta la variable de entorno GEMINI_API_KEY.")
    return clave

def modelo_pedido():
    """Que modelo se quiere: 'simulado' (por omision) o 'real'."""
    return os.environ.get("MODELO", "simulado")

def respaldo_permitido():
    """El respaldo solo se activa si alguien lo permite a proposito."""
    return os.environ.get("PERMITIR_RESPALDO", "0") == "1"
