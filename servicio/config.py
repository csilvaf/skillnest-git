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
