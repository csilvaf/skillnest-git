LARGA = "a" * 600

CASOS = [
    {"id": "V-01", "descripcion": "consulta con respuesta en el manual", "metodo": "POST", "ruta": "/consultas", "json": {"sintomas": "La consola se apaga a los 10 segundos"}, "estado": 200, "contiene": "manual_ps5.pdf"},
    {"id": "V-02", "descripcion": "consulta que el manual no cubre", "metodo": "POST", "ruta": "/consultas", "json": {"sintomas": "Receta de pastel"}, "estado": 200, "contiene": '"fuentes":[]'},
    {"id": "V-03", "descripcion": "estado de un ticket existente", "metodo": "GET", "ruta": "/tickets/TKT-1001", "estado": 200, "contiene": "diagnóstico"},
    {"id": "V-04", "descripcion": "comprobacion de salud", "metodo": "GET", "ruta": "/salud", "estado": 200, "contiene": "ok"},
    {"id": "I-01", "descripcion": "falta el campo sintomas", "metodo": "POST", "ruta": "/consultas", "json": {}, "estado": 422, "contiene": "entrada_invalida"},
    {"id": "I-02", "descripcion": "sintomas vacio", "metodo": "POST", "ruta": "/consultas", "json": {"sintomas": ""}, "estado": 422, "contiene": "at least 3 characters"},
    {"id": "I-03", "descripcion": "sintomas solo con espacios", "metodo": "POST", "ruta": "/consultas", "json": {"sintomas": "   "}, "estado": 422, "contiene": "at least 3 characters"},
    {"id": "I-04", "descripcion": "sintomas de 600 caracteres", "metodo": "POST", "ruta": "/consultas", "json": {"sintomas": LARGA}, "estado": 422, "contiene": "at most 500 characters"},
    {"id": "I-05", "descripcion": "sintomas con tipo incorrecto", "metodo": "POST", "ruta": "/consultas", "json": {"sintomas": 123}, "estado": 422, "contiene": "valid string"},
    {"id": "I-06", "descripcion": "cuerpo que no es JSON valido", "metodo": "POST", "ruta": "/consultas", "contenido": '{"sintomas": ', "estado": 422, "contiene": "JSON decode error"},
    {"id": "I-07", "descripcion": "identificador de ticket mal formado", "metodo": "GET", "ruta": "/tickets/ABC", "estado": 422, "contiene": "ticket_id"},
    {"id": "I-08", "descripcion": "ticket que no existe", "metodo": "GET", "ruta": "/tickets/TKT-9999", "estado": 404, "contiene": "no_encontrado"},
    {"id": "I-09", "descripcion": "metodo no permitido", "metodo": "GET", "ruta": "/consultas", "estado": 405, "contiene": "metodo_no_permitido"},
    {"id": "I-10", "descripcion": "ruta que no existe", "metodo": "GET", "ruta": "/ruta-inexistente", "estado": 404, "contiene": "no_encontrado"},
]

def ejecutar_caso(cliente, caso):
    if "contenido" in caso:
        r = cliente.request(caso["metodo"], caso["ruta"], content=caso["contenido"], headers={"Content-Type": "application/json"})
    else:
        r = cliente.request(caso["metodo"], caso["ruta"], json=caso.get("json"))
    ok = r.status_code == caso["estado"] and caso["contiene"] in r.text
    return ok, r.status_code, r.text
