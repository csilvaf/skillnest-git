from pydantic import BaseModel, ConfigDict, ValidationError, TypeAdapter

class ContratoIncumplido(Exception):
    pass

class Fragmento(BaseModel):
    model_config = ConfigDict(extra="forbid")
    fuente: str
    texto: str

def exigir(tipo, valor, componente):
    try:
        TypeAdapter(tipo).validate_python(valor)
    except ValidationError as e:
        problemas = "; ".join(f"{'.'.join(str(p) for p in err['loc']) or 'valor'}: {err['msg']}" for err in e.errors())
        raise ContratoIncumplido(f"{componente} no cumple su contrato: {problemas}") from e
