import logging

from servicio import cadena, respaldo

logger = logging.getLogger("servicio")

TICKETS = {
    "TKT-1001": "en diagnóstico",
    "TKT-1002": "reparado",
}


def responder(sintomas: str):
    modelo = respaldo.elegir_modelo()
    texto, fuentes = cadena.ejecutar(sintomas, modelo)
    logger.info(
        "consulta atendida longitud=%d fuentes=%d",
        len(sintomas),
        len(fuentes),
    )
    return texto, fuentes


def consulta_ticket(ticket_id: str):
    return TICKETS.get(ticket_id)
