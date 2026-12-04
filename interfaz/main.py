import os
import json
import urllib.request
import urllib.error
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse

API_URL = os.environ.get("API_URL", "http://api:8000")
app = FastAPI(title="Interfaz del Asistente de Soporte")

PAGINA = """
<!DOCTYPE html>
<meta charset="utf-8">
<title>Asistente de Soporte</title>
<h1>Diagnóstico de Consolas y PC</h1>
<input id="q" size="60" placeholder="Ej: La consola se apaga a los 10 segundos...">
<button onclick="preguntar()">Diagnosticar</button>
<pre id="r"></pre>
<script>
async function preguntar() {
    const q = encodeURIComponent(document.getElementById("q").value);
    const r = await fetch("/preguntar?texto=" + q);
    document.getElementById("r").textContent = JSON.stringify(await r.json(), null, 2);
}
</script>
"""

@app.get("/", response_class=HTMLResponse)
def inicio():
    return PAGINA

@app.get("/salud")
def salud():
    return {"estado": "ok", "api": API_URL}

@app.get("/preguntar")
def preguntar(texto: str):
    # Ojo aquí: mandamos "sintomas" porque así lo exige tu API actual
    datos = json.dumps({"sintomas": texto}).encode()
    peticion = urllib.request.Request(
        f"{API_URL}/consultas",
        data=datos,
        headers={"Content-Type": "application/json"}
    )
    try:
        with urllib.request.urlopen(peticion, timeout=10) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        return JSONResponse(json.loads(e.read()), status_code=e.code)
    except OSError:
        return JSONResponse(
            {"codigo": "api_no_disponible", "mensaje": "No se pudo contactar a la API."},
            status_code=502
        )
