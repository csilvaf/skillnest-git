from servicio.cadena import construir_prompt
def test_el_prompt_incluye_la_pregunta_y_el_contexto():
    res = construir_prompt("falla PS5", [{"fuente": "x", "texto": "APU sobrecalentada"}])
    assert "falla PS5" in res and "APU" in res
def test_varios_fragmentos_van_uno_por_linea():
    res = construir_prompt("x", [{"fuente": "1", "texto": "A"}, {"fuente": "2", "texto": "B"}])
    assert "- A" in res and "- B" in res
def test_contrato_prompt():
    assert isinstance(construir_prompt("x", []), str)
