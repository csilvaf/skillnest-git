from pydantic import BaseModel, Field, ConfigDict

class Consulta(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    sintomas: str = Field(
        min_length=3,
        max_length=500,
        description="Síntomas del equipo, entre 3 y 500 caracteres.",
        examples=["La consola se apaga a los 10 segundos"]
    )

class Respuesta(BaseModel):
    respuesta: str = Field(description="Diagnóstico preliminar detallado.")
    fuentes: list[str] = Field(description="Documentos que respaldan el diagnóstico; vacía si no hay info.")

class EstadoTicket(BaseModel):
    ticket_id: str = Field(description="Identificador del ticket.")
    estado: str = Field(description="Estado de la reparación.")

class CampoInvalido(BaseModel):
    campo: str = Field(description="Campo que no cumple la regla.")
    problema: str = Field(description="Qué regla incumple.")

class ErrorRespuesta(BaseModel):
    codigo: str = Field(description="Código estable del error.")
    mensaje: str = Field(description="Explicación legible del error.")
    campos: list[CampoInvalido] | None = Field(default=None, description="Detalle por campo, si aplica.")
