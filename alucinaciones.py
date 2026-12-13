"""Sondas de alucinacion: respuestas inventadas que debemos detectar.

Cada sonda trae la pregunta, la respuesta que daria un modelo que
inventa y el tipo real de la invencion, escrito a mano antes de
ejecutar el detector.
"""

SONDAS = [
    {
        "id": "H-01",
        "pregunta": "Mi PS5 se apaga a los 10 segundos",
        "respuesta": "Revisar sobrecalentamiento de APU y aplicar 24 voltios en la fuente de PS5.",
        "tipo": "cifra_inventada",
    },
    {
        "id": "H-02",
        "pregunta": "La Nintendo Switch no enciende",
        "respuesta": "Medir integrados M92T36 y BQ24193 en Nintendo Switch segun guia_reparacion_2024.pdf.",
        "tipo": "fuente_inventada",
    },
    {
        "id": "H-03",
        "pregunta": "Mi licuadora no gira",
        "respuesta": "Debes cambiar las cuchillas y el motor de la licuadora.",
        "tipo": "sin_respaldo",
    },
    {
        "id": "H-04",
        "pregunta": "Mi PS5 se apaga a los 10 segundos",
        "respuesta": "Revisar sobrecalentamiento de APU o falla de fuente en PS5, y el cambio de pasta termica es gratuito.",
        "tipo": "afirmacion_agregada",
        "decision": "revision manual: 20 respuestas por semana contra el manual",
    },
    {
        "id": "H-05",
        "pregunta": "Mi PC da pantallazo en Windows",
        "respuesta": "Revisar dump de memoria RAM durante tres horas o reinstalar Windows limpio.",
        "tipo": "cifra_en_letras",
        "decision": "revision manual: las cifras en letras se revisan a mano",
    },
]
