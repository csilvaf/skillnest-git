from fastapi.testclient import TestClient
from servicio.main import app
import sys

cliente = TestClient(app)
SINTOMA_PRUEBA = "La consola se apaga a los 10 segundos"

def esquema():
    return cliente.get("/openapi.json").json()

def docs_navegables():
    r = cliente.get("/docs")
    if r.status_code != 200:
        return False, f"/docs responde {r.status_code}"
    return True, f"rutas documentadas: {sorted(esquema()['paths'])}"

def campos_documentados():
    esquemas = esquema()["components"]["schemas"]
    sin = [
        f"{nombre}.{campo}"
        for nombre in ("Consulta", "Respuesta")
        for campo, datos in esquemas[nombre]["properties"].items()
        if "description" not in datos
    ]
    if sin:
        return False, f"sin descripcion: {sin}"
    return True, "todos los campos tienen descripcion"

def ca_01():
    r = cliente.post("/consultas", json={"sintomas": SINTOMA_PRUEBA})
    ok = r.status_code == 200 and set(r.json()) == {"respuesta", "fuentes"}
    return ok, f"estado {r.status_code}, campos {sorted(r.json())}"

def ca_02():
    r = cliente.post("/consultas", json={"sintomas": SINTOMA_PRUEBA})
    datos = r.json()
    ok = "manual_ps5.pdf" in datos["fuentes"]
    return ok, f"fuentes: {datos['fuentes']}"

def ca_03():
    r = cliente.post("/consultas", json={"sintomas": "Receta de pastel"})
    datos = r.json()
    ok = datos["fuentes"] == [] and datos["respuesta"].startswith("No encuentro")
    return ok, f"fuentes: {datos['fuentes']}"

COMPROBACIONES = [
    ("DOC-1", "documentacion en /docs", docs_navegables),
    ("DOC-2", "campos documentados", campos_documentados),
    ("CA-01", "respuesta JSON con respuesta y fuentes", ca_01),
    ("CA-02", "fuente manual_ps5.pdf citada", ca_02),
    ("CA-03", "caso negativo (receta): sin informacion ni fuentes", ca_03),
]

def ejecutar(comprobaciones):
    cumplidas = 0
    for id, descripcion, prueba in comprobaciones:
        try:
            ok, evidencia = prueba()
        except Exception as error:
            ok = False
            evidencia = f"error: {type(error).__name__}({error})"
        estado = "PASA" if ok else "FALLA"
        print(f"{estado} {id} {descripcion} -> {evidencia}")
        cumplidas += 1 if ok else 0
    print(f"\n{cumplidas} de {len(comprobaciones)} comprobaciones cumplidas")
    return cumplidas == len(comprobaciones)

if __name__ == "__main__":
    sys.exit(0 if ejecutar(COMPROBACIONES) else 1)
