from pydantic import BaseModel, Field

class Consulta(BaseModel):
    sintomas: str = Field(
        description="Síntomas del equipo (consola o PC) descritos por el usuario.",
        examples=["La consola se apaga a los 10 segundos"]
    )

class Respuesta(BaseModel):
    respuesta: str = Field(description="Diagnóstico preliminar detallado.")
    fuentes: list[str] = Field(description="Documentos técnicos que respaldan el diagnóstico; vacía si no hay info.")
