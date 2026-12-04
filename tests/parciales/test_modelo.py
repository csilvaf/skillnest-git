from servicio.cadena import ModeloSimulado
def test_responde_con_lo_que_dice_el_contexto():
    assert "APU" in ModeloSimulado().generar("Contexto:\n- APU\nPregunta: x")
def test_modelo_sin_info():
    assert "No encuentro" in ModeloSimulado().generar("Contexto:\n\nPregunta: x")
def test_contrato_devuelve_un_texto():
    assert isinstance(ModeloSimulado().generar("Contexto:\n\nPregunta: x"), str)
