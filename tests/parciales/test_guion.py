import re

import medir_guion as m

TEXTO = m.GUION.read_text(encoding="utf-8")
DICE = int(re.search(r"(\d+)\s+pruebas", TEXTO).group(1))


def test_el_guion_del_proyecto_cumple_las_reglas_baratas():
    for regla in (
        m.secciones_y_tiempo,
        m.palabras_por_seccion,
        m.identificadores,
        m.riesgos_mayores,
        m.diapositivas,
        m.pendientes_y_secretos,
    ):
        ok, evidencia = regla(TEXTO)
        assert ok, evidencia


def test_una_seccion_que_no_cabe_en_su_tiempo_falla():
    largo = TEXTO.replace(
        "## 2. Arquitectura",
        ("Otra frase de relleno. " * 12) + "\n\n## 2. Arquitectura",
    )
    ok, evidencia = m.palabras_por_seccion(largo)
    assert not ok
    assert "problema" in evidencia


def test_un_tiempo_que_no_suma_ocho_falla():
    ok, evidencia = m.secciones_y_tiempo(
        TEXTO.replace("## 2. Arquitectura (2 min)", "## 2. Arquitectura (3 min)")
    )
    assert not ok
    assert "9" in evidencia


def test_ped_1001_no_se_confunde_con_un_identificador():
    assert m.IDENTIFICADOR.findall("Pedidos PED-1001 y D-03.") == [("D", "03")]


def test_una_cifra_vieja_falla(monkeypatch):
    monkeypatch.setattr(m, "pruebas_que_pasan", lambda: DICE + 1)
    ok, evidencia = m.cifras(TEXTO)
    assert not ok
    assert f"dice {DICE} pruebas y hay {DICE + 1}" in evidencia


def test_las_cifras_vigentes_pasan(monkeypatch):
    monkeypatch.setattr(m, "pruebas_que_pasan", lambda: DICE)
    ok, evidencia = m.cifras(TEXTO)
    assert ok, evidencia


def test_un_guion_sin_cifras_no_pasa_en_vacio():
    ok, _ = m.cifras("Un guion sin numeros.")
    assert not ok


def test_demo_coincide_detecta_paso_distinto():
    alterado = TEXTO.replace("PASO-3. El estado de un ticket", "PASO-3. Otro titulo")
    ok, evidencia = m.demo_coincide(alterado)
    assert not ok
    assert "PASO-3" in evidencia


def test_demo_coincide_detecta_paso_de_menos():
    sin_ultimo = "\n".join(
        l for l in TEXTO.splitlines() if not l.startswith("- PASO-7.")
    )
    ok, evidencia = m.demo_coincide(sin_ultimo)
    assert not ok
    assert "6" in evidencia


def test_demo_coincide_detecta_guion_sin_pasos():
    sin_pasos = TEXTO.replace("- PASO-1. Servicio vivo\n", "")
    ok, _ = m.demo_coincide(sin_pasos)
    assert not ok
