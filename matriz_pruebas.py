"""Mi Matriz de Pruebas: cinco escenarios sobre el asistente.

Cada escenario declara la peticion, lo que espera y que requisito
o criterio de la ficha cubre. Se ejecuta con ejecutar_matriz.py.
"""

MATRIZ = [
    {
        "id": "MP-01",
        "tipo": "valido",
        "escenario": "mayusculas y espacios sobrantes",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"sintomas": "  LA CONSOLA SE APAGA A LOS 10 SEGUNDOS  "},
        },
        "esperado": {
            "estado": 200,
            "contiene": ["APU"],
            "fuentes": ["manual_ps5.pdf"],
        },
        "cubre": ["RF-01", "RF-02", "CA-01", "CA-02"],
    },
    {
        "id": "MP-02",
        "tipo": "invalido",
        "escenario": "cuerpo sin el campo sintomas",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {},
        },
        "esperado": {
            "estado": 422,
            "contiene": ["sintomas"],
        },
        "cubre": ["RF-01"],
    },
    {
        "id": "MP-03",
        "tipo": "borde",
        "escenario": "501 caracteres, uno sobre el limite",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"sintomas": "a" * 501},
        },
        "esperado": {
            "estado": 422,
            "contiene": ["500"],
        },
        "cubre": ["RF-01"],
    },
    {
        "id": "MP-04",
        "tipo": "borde",
        "escenario": "ticket bien escrito que no existe",
        "peticion": {
            "metodo": "GET",
            "ruta": "/tickets/TKT-9999",
        },
        "esperado": {
            "estado": 404,
            "contiene": ["no_encontrado"],
        },
        "cubre": ["RF-03", "CA-04"],
    },
    {
        "id": "MP-05",
        "tipo": "invalido",
        "escenario": "sintomas hechos solo de espacios",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"sintomas": "     "},
        },
        "esperado": {
            "estado": 422,
            "contiene": ["entrada_invalida"],
        },
        "cubre": ["RF-01"],
    },
]
