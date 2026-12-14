from servicio.cadena import recuperar


def test_recupera_falla_ps5():
    assert len(recuperar("se apaga a los 10 segundos")) > 0


def test_fuera_del_manual_vacio():
    assert recuperar("licuadora") == []


def test_contrato_recuperar():
    for f in recuperar("se apaga"):
        assert "fuente" in f and "texto" in f


def test_limitacion_lim_02_otro_idioma_y_sinonimos():
    """Documenta lo que no hace: ver LIM-02 en docs/limitaciones.md."""
    assert recuperar("console shuts down") == []
    assert recuperar("La maquina deja de andar de golpe") == []
