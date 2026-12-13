from servicio.fundamentacion import problemas_de_respaldo

SIN_INFO = "No encuentro informacion en el manual."
PLAZO = [{"fuente": "manual_ps5.pdf", "texto": "Revisar fuente en PS5."}]


def codigos(respuesta, fragmentos):
    problemas = problemas_de_respaldo(respuesta, fragmentos, SIN_INFO)
    return [codigo for codigo, _ in problemas]


def test_copiar_el_fragmento_no_tiene_problemas():
    assert codigos("Revisar fuente en PS5.", PLAZO) == []


def test_una_cifra_que_no_esta_en_el_apoyo_se_detecta():
    assert codigos("Aplicar 24 voltios en PS5.", PLAZO) == ["cifra_inventada"]


def test_un_documento_que_no_se_recupero_se_detecta():
    respuesta = "Revisar fuente en PS5 segun reglas.pdf."
    assert codigos(respuesta, PLAZO) == ["fuente_inventada"]


def test_las_cifras_del_nombre_de_un_documento_no_cuentan():
    respuesta = "Revisar fuente en PS5 segun reglas_2024.pdf."
    assert codigos(respuesta, PLAZO) == ["fuente_inventada"]


def test_responder_sin_fragmentos_se_detecta():
    assert codigos("Si, cambie el motor.", []) == ["sin_respaldo"]


def test_admitir_que_no_hay_informacion_es_correcto():
    assert codigos(SIN_INFO, []) == []


def test_contrato_cada_problema_es_codigo_y_detalle_de_texto():
    problemas = problemas_de_respaldo("Si, 24 voltios.", [], SIN_INFO)
    assert problemas
    for problema in problemas:
        assert len(problema) == 2
        assert all(isinstance(parte, str) for parte in problema)


def test_limite_no_ve_una_cifra_escrita_con_letras():
    assert codigos("Esperar quince minutos en PS5.", PLAZO) == []
