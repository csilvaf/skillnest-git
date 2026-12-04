from servicio.cadena import empaquetar
def test_empaqueta_texto_y_fuente():
    t, f = empaquetar("texto", [{"fuente": "manual.pdf", "texto": "A"}])
    assert t == "texto" and f == ["manual.pdf"]
def test_no_repite_fuentes():
    _, f = empaquetar("t", [{"fuente": "A.pdf", "texto": "1"}, {"fuente": "A.pdf", "texto": "2"}])
    assert f == ["A.pdf"]
def test_contrato_empaquetar():
    res = empaquetar("t", [])
    assert isinstance(res, tuple) and len(res) == 2
