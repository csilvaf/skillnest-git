from fastapi import FastAPI
from servicio import logica
from servicio.esquemas import Consulta, Respuesta

app = FastAPI(
    title="Asistente de Soporte Técnico",
    version="1.0.0",
    description="API de diagnóstico técnico para consolas y PC mediante RAG."
)

@app.get("/salud", tags=["sistema"], summary="Comprobar el servicio")
def salud():
    """Verifica que el servicio backend esté levantado y respondiendo."""
    return {"estado": "ok"}

@app.post(
    "/consultas",
    response_model=Respuesta,
    tags=["consultas"],
    summary="Consultar diagnóstico"
)
def consultar(consulta: Consulta):
    """
    Recibe los síntomas de un equipo y devuelve un diagnóstico preliminar 
    basado en los manuales del taller, junto con las fuentes citadas.
    """
    texto, fuentes = logica.responder(consulta.sintomas)
    return Respuesta(respuesta=texto, fuentes=fuentes)
