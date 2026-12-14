"""Registro de la prueba de transferencia con un companero.

Una persona que no conoce el proyecto lo pone en marcha usando solo
el README y docs/api.md, mientras quien lo hizo la observa sin
ayudarla. Aqui se anota lo que paso, no lo que se quiso decir.
"""

LECTOR = "Companero de curso, en Windows 11"
META = {"minutos": 30, "preguntas": 0}
CAUSAS = ("documentacion", "entorno", "expectativa", "producto")
ESTADOS = ("resuelta", "declarada")

PASADAS = [
    {
        "numero": 1,
        "minutos": 34,
        "preguntas_al_autor": 2,
        "llego_a_respuesta": True,
    },
    {
        "numero": 2,
        "minutos": 19,
        "preguntas_al_autor": 0,
        "llego_a_respuesta": True,
    },
]

OBSERVACIONES = [
    {
        "id": "T-01",
        "pasada": 1,
        "momento": "usar la API",
        "que_paso": (
            "Probo /tickets/TKT-1003 y recibio 404. No sabia "
            "que tickets existen."
        ),
        "pregunto": True,
        "causa": "documentacion",
        "arreglo": (
            "Tabla de tickets que existen en docs/api.md y "
            "una frase en el README."
        ),
        "verificacion": ("docs/api.md", "Tickets que existen"),
        "estado": "resuelta",
    },
    {
        "id": "T-02",
        "pasada": 1,
        "momento": "usar la API",
        "que_paso": (
            "No entendio la diferencia entre modelo y "
            "modelo_activo en /salud."
        ),
        "pregunto": False,
        "causa": "documentacion",
        "arreglo": "Tabla con el significado de los campos de /salud.",
        "verificacion": ("docs/api.md", "Campos de la respuesta"),
        "estado": "resuelta",
    },
    {
        "id": "T-03",
        "pasada": 1,
        "momento": "usar la API",
        "que_paso": "En PowerShell, curl no acepto el cuerpo JSON.",
        "pregunto": False,
        "causa": "entorno",
        "arreglo": (
            "Un ejemplo en Python, de una linea, junto a cada curl."
        ),
        "verificacion": ("docs/api.md", "En Windows PowerShell"),
        "estado": "resuelta",
    },
    {
        "id": "T-04",
        "pasada": 1,
        "momento": "probar un error",
        "que_paso": (
            "Arranco con MODELO=real, recibio 503 y no hallo "
            "ese estado en docs/api.md."
        ),
        "pregunto": True,
        "causa": "documentacion",
        "arreglo": (
            "El 503 se declara en /salud y /consultas, con "
            "los ejemplos E-08 y E-09."
        ),
        "verificacion": ("docs/api.md", "E-08"),
        "estado": "resuelta",
    },
    {
        "id": "T-05",
        "pasada": 1,
        "momento": "hacer preguntas",
        "que_paso": (
            'Pregunto "console shuts down" y el servicio no '
            "encontro respuesta."
        ),
        "pregunto": False,
        "causa": "producto",
        "arreglo": (
            "Se declara como limitacion: solo reconoce "
            "palabras clave en espanol."
        ),
        "ref": "LIM-02",
        "estado": "declarada",
    },
    {
        "id": "T-06",
        "pasada": 1,
        "momento": "hacer preguntas",
        "que_paso": (
            'Pregunto "La maquina deja de andar de golpe" y no hubo '
            'respuesta: "maquina" no es una palabra clave.'
        ),
        "pregunto": False,
        "causa": "producto",
        "arreglo": "Es la misma limitacion: no entiende sinonimos.",
        "ref": "LIM-02",
        "estado": "declarada",
    },
]
