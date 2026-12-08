from servicio import cadena, respaldo

def responder(sintomas: str):
    return cadena.ejecutar(sintomas, respaldo.elegir_modelo())

def consulta_ticket(ticket_id: str):
    TICKETS = {"TKT-1001": "en diagnóstico", "TKT-1002": "reparado"}
    return TICKETS.get(ticket_id)
