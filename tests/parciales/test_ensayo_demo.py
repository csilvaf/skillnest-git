import ensayo_demo as e


def test_evaluar_acepta_respuesta_valida():
    paso = e.PASOS[0]
    ok, _ = e.evaluar(
        paso,
        200,
        '{"estado":"ok","modelo_activo":"simulado"}',
        0.1,
    )
    assert ok


def test_evaluar_rechaza_estado_distinto():
    paso = e.PASOS[0]
    ok, evidencia = e.evaluar(paso, 503, "error", 0.1)
    assert not ok
    assert "503" in evidencia


def test_evaluar_rechaza_texto_ausente_y_respuesta_lenta():
    paso = e.PASOS[1]
    ok_t, ev_t = e.evaluar(paso, 200, '{"respuesta":"sin fuente"}', 0.1)
    assert not ok_t
    assert "manual_ps5.pdf" in ev_t

    ok_l, ev_l = e.evaluar(
        paso, 200, '{"manual_ps5.pdf": true}', e.TOPE_DE_RESPUESTA + 0.5
    )
    assert not ok_l
    assert "tope" in ev_l


def test_si_el_servicio_no_arranca_ningun_paso_pasa_en_vacio():
    resultados, _, _ = e.ensayar({"con_modelo": None, "sin_modelo": None})
    assert len(resultados) == len(e.PASOS)
    assert not any(ok for _, _, ok, _ in resultados)


def test_hablar_mas_de_la_cuenta_no_cabe():
    ok_alto, _ = e.tiempo(habla=70.0, servicio=0.0)
    assert not ok_alto
    ok_bajo, _ = e.tiempo(habla=40.0, servicio=0.0)
    assert ok_bajo
