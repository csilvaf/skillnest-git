TICKETS = {
    "TKT-1001": "En diagnóstico",
    "TKT-1002": "Reparado - Listo para retiro"
}

def consulta_ticket(ticket_id: str):
    return TICKETS.get(ticket_id)

def responder(sintomas: str):
    texto = sintomas.lower()
    if "apaga" in texto and "10 segundos" in texto:
        return "Posible falla en la fuente de poder o APU.", ["manual_ps5.pdf"]
    if "pastel" in texto or "receta" in texto:
        return "No encuentro informacion en los manuales técnicos sobre esa consulta.", []
    return "Diagnóstico genérico: revisar componentes y voltajes básicos.", ["manual_generico.pdf"]
