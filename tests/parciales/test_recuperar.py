from servicio.cadena import recuperar
def test_recupera_falla_ps5():
    assert len(recuperar("se apaga a los 10 segundos")) > 0
def test_fuera_del_manual_vacio():
    assert recuperar("licuadora") == []
def test_contrato_recuperar():
    for f in recuperar("se apaga"):
        assert "fuente" in f and "texto" in f
