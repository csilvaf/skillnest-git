from servicio import cadena

def responder(sintomas: str):
    texto, fuentes = cadena.ejecutar(sintomas)
    return texto, fuentes

def consulta_ticket(ticket_id: str):
    TICKETS = {"TKT-1001": "en diagnóstico", "TKT-1002": "reparado"}
    return TICKETS.get(ticket_id)
