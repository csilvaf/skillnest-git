from pathlib import Path

import rubrica_gate3 as r
import verificar_gate3 as g


def test_pesos_suman_cien():
    assert sum(c["peso"] for c in r.CRITERIOS) == 100


def test_fuentes_de_rubrica_tienen_comando_y_archivos_existen():
    en_rubrica = {
        f for c in r.CRITERIOS for f in c["fuentes"]
    } | {
        f for nc in r.NO_COMPENSABLES for f in nc["fuentes"]
    }
    for f in en_rubrica:
        assert f in g.FUENTES, f"falta fuente {f}"
        orden, _ = g.FUENTES[f]
        if len(orden) >= 2 and orden[1].endswith(".py"):
            assert Path(orden[1]).is_file(), f"no existe {orden[1]}"


def test_una_fuente_a_medias_resta_solo_su_parte():
    resultados = {k: (1, 1) for k in g.FUENTES}
    resultados["readme"] = (4, 8)
    resultados["transferencia"] = (6, 6)
    por_id = {c["id"]: p for c, p, _ in g.puntuar(resultados)}
    assert por_id["C7"] == 5.0 * (0.5 + 1.0) / 2.0
    assert por_id["C1"] == 10.0


def test_un_criterio_sin_evidencia_vale_cero():
    resultados = {
        k: (1, 1)
        for k in g.FUENTES
        if k not in ("readme", "transferencia")
    }
    por_id = {c["id"]: p for c, p, _ in g.puntuar(resultados)}
    assert por_id["C7"] == 0.0


def test_un_secreto_expuesto_no_se_compensa_con_el_resto():
    resultados = {k: (1, 1) for k in g.FUENTES}
    resultados["secretos"] = (4, 5)
    fallan = g.no_compensables_que_fallan(resultados)
    assert [nc["id"] for nc, _ in fallan] == ["NC-4"]
    assert g.decidir(95.0, fallan, [])[0] == "NO APRUEBA"


def test_sin_evidencia_de_un_no_compensable_tambien_falla():
    resultados = {k: (1, 1) for k in g.FUENTES}
    del resultados["secretos"]
    fallan = g.no_compensables_que_fallan(resultados)
    assert "sin evidencia" in fallan[0][1]
    assert "NC-3" not in [nc["id"] for nc, _ in fallan]
    assert [id_ for id_, _ in g.confirma_el_evaluador()] == [
        "NC-3",
        "NC-4",
    ]
