from servicio import config
import pytest
def test_entorno_por_omision(monkeypatch):
    monkeypatch.delenv("ENTORNO", raising=False)
    assert config.entorno() == "desarrollo"
def test_sin_clave_pedirla_falla(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(config.ConfiguracionIncompleta):
        config.clave_modelo()
def test_contrato_clave_es_texto(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    assert isinstance(config.clave_modelo(), str)
