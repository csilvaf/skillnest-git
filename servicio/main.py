from typing import Annotated
from fastapi import FastAPI, HTTPException, Path
from fastapi.responses import JSONResponse
from servicio.esquemas import Consulta, Respuesta, EstadoTicket, ErrorRespuesta
from servicio import logica, config, respaldo
from servicio.errores import registrar

app = FastAPI(
    title="Asistente de Soporte Técnico",
    version="1.0.0",
    description="API de diagnóstico técnico RAG."
)

registrar(app)

ERRORES = {
    404: {"model": ErrorRespuesta, "description": "El recurso no existe."},
    422: {"model": ErrorRespuesta, "description": "Entrada invalida."},
    503: {"model": ErrorRespuesta, "description": "El modelo no esta disponible."},
}


@app.get(
    "/salud",
    tags=["sistema"],
    summary="Comprobar el servicio",
    responses={503: ERRORES[503]},
)
def salud():
    modelo = "configurado" if config.modelo_configurado() else "sin clave"
    datos = {"entorno": config.entorno(), "modelo": modelo}
    try:
        activo = respaldo.elegir_modelo().nombre
    except respaldo.ModeloNoDisponible as exc:
        datos = {
            **datos,
            "estado": "error",
            "modelo_activo": "ninguno",
            "motivo": str(exc),
        }
        return JSONResponse(datos, status_code=503)
    return {"estado": "ok", "modelo_activo": activo, **datos}


@app.post(
    "/consultas",
    response_model=Respuesta,
    tags=["consultas"],
    summary="Consultar diagnóstico",
    responses={422: ERRORES[422], 503: ERRORES[503]},
)
def consultar(consulta: Consulta):
    texto, fuentes = logica.responder(consulta.sintomas)
    return Respuesta(respuesta=texto, fuentes=fuentes)


@app.get(
    "/tickets/{ticket_id}",
    response_model=EstadoTicket,
    tags=["tickets"],
    summary="Consultar estado de reparación",
    responses={404: ERRORES[404], 422: ERRORES[422]},
)
def consultar_ticket(
    ticket_id: Annotated[
        str,
        Path(
            pattern=r"^TKT-\d{4}$",
            description="Identificador con formato TKT-0000.",
            examples=["TKT-1001"],
        ),
    ]
):
    estado = logica.consulta_ticket(ticket_id)
    if estado is None:
        raise HTTPException(
            status_code=404, detail=f"No existe el ticket {ticket_id}."
        )
    return EstadoTicket(ticket_id=ticket_id, estado=estado)
