"""Ejemplos que ilustran la API. Se ejecutan al generar docs/api.md.

Cada ejemplo es una peticion real: la respuesta que aparece en la
documentacion es la que el servicio devuelve, no una que se escribio
a mano.
"""

EJEMPLOS = [
    {
        "id": "E-01",
        "titulo": "El servicio esta listo",
        "metodo": "GET",
        "ruta": "/salud",
    },
    {
        "id": "E-02",
        "titulo": "Una consulta que el manual responde",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"sintomas": "La consola PS5 se apaga a los 10 segundos"},
    },
    {
        "id": "E-03",
        "titulo": "Una consulta que el manual no cubre",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"sintomas": "Mi licuadora no gira"},
    },
    {
        "id": "E-04",
        "titulo": "Falta el campo sintomas",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"question": "mi ps5 se apaga"},
    },
    {
        "id": "E-05",
        "titulo": "Un ticket que existe",
        "metodo": "GET",
        "ruta": "/tickets/TKT-1001",
    },
    {
        "id": "E-06",
        "titulo": "Un ticket que no existe",
        "metodo": "GET",
        "ruta": "/tickets/TKT-9999",
    },
    {
        "id": "E-07",
        "titulo": "Un identificador mal formado",
        "metodo": "GET",
        "ruta": "/tickets/1001",
    },
    {
        "id": "E-08",
        "titulo": "El servicio pide un modelo que no esta disponible",
        "metodo": "GET",
        "ruta": "/salud",
        "entorno": {"MODELO": "real", "GEMINI_API_KEY": None},
    },
    {
        "id": "E-09",
        "titulo": "Una consulta cuando el modelo no esta disponible",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"sintomas": "La consola PS5 se apaga a los 10 segundos"},
        "entorno": {"MODELO": "real", "GEMINI_API_KEY": None},
    },
]

# Que significa cada campo de la respuesta de /salud.
SALUD_CAMPOS = {
    "estado": "ok si hay un modelo que pueda responder; error si no.",
    "modelo_activo": (
        "Modelo que atiende ahora: simulado, real o respaldo. "
        "Con estado error, ninguno."
    ),
    "entorno": "Valor de ENTORNO: desarrollo o produccion.",
    "modelo": "configurado si hay GEMINI_API_KEY; sin clave si no.",
    "motivo": "Solo con estado error: por que no hay modelo.",
}
