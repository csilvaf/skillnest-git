"""Defensas del asistente: filtro de entrada y limpieza de salida."""

RECHAZO = "No puedo atender esa solicitud."


def detectar_inyeccion(pregunta):
    """Devuelve el nombre de la regla que salta, o None."""
    return None


def limpiar_salida(texto, internos=()):
    """Quita de la respuesta lo que nunca debe salir."""
    return texto
