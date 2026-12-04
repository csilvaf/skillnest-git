from servicio.logica import consulta_ticket
def test_ticket_existe():
    assert consulta_ticket("TKT-1001") == "en diagnostico"
def test_pedido_inexistente_devuelve_none():
    assert consulta_ticket("TKT-9999") is None
def test_contrato_estado_texto_o_none():
    res = consulta_ticket("TKT-1001")
    assert isinstance(res, str) or res is None
