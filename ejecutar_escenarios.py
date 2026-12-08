import sys, time
import httpx2
from escenarios import ESCENARIOS

DESTINOS = {
    "interfaz": "http://127.0.0.1:8080",
    "api": "http://127.0.0.1:8000",
}

def enviar(base, pregunta, destino):
    if destino == "interfaz":
        return httpx2.get(base + "/preguntar", params={"texto": pregunta}, timeout=10)
    return httpx2.post(base + "/consultas", json={"sintomas": pregunta}, timeout=10)

def evaluar(escenario, respuesta):
    motivos = []
    if respuesta.status_code != escenario["estado"]:
        motivos.append(f"estado {respuesta.status_code}, se esperaba {escenario['estado']}")
    texto = respuesta.text
    for esperado in escenario.get("contiene", []):
        if esperado not in texto:
            motivos.append(f"falta '{esperado}'")
    for prohibido in escenario.get("no_contiene", []):
        if prohibido in texto:
            motivos.append(f"no debia aparecer '{prohibido}'")
    if "fuentes" in escenario:
        try:
            fuentes = respuesta.json().get("fuentes")
        except ValueError:
            fuentes = None
        if fuentes != escenario["fuentes"]:
            motivos.append(f"fuentes {fuentes}, se esperaba {escenario['fuentes']}")
    return motivos

def correr(destino="interfaz"):
    base = DESTINOS[destino]
    resultados = []
    for e in ESCENARIOS:
        inicio = time.perf_counter()
        try:
            respuesta = enviar(base, e["pregunta"], destino)
            motivos = evaluar(e, respuesta)
            estado, cuerpo = respuesta.status_code, respuesta.text
        except httpx2.HTTPError as error:
            motivos = [f"sin respuesta: {type(error).__name__}"]
            estado, cuerpo = 0, ""
        ms = round((time.perf_counter() - inicio) * 1000)
        resultados.append({
            "id": e["id"], "categoria": e["categoria"], "estado": estado, "ms": ms,
            "motivos": motivos, "cuerpo": cuerpo, "descripcion": e["descripcion"]
        })
    return resultados

def imprimir(resultados):
    for r in resultados:
        marca = "PASA " if not r["motivos"] else "FALLA"
        print(f"{marca} {r['id']} {r['categoria']:<16} {r['estado']:>3} {r['ms']:>4} ms {r['descripcion']}")
        for motivo in r["motivos"]:
            print(f"   -> {motivo}")
    cumplidos = sum(1 for r in resultados if not r["motivos"])
    print(f"\n{cumplidos} de {len(resultados)} escenarios cumplidos")
    return cumplidos == len(resultados)

def firma(resultados):
    return [(r["id"], r["estado"], tuple(r["motivos"])) for r in resultados]

if __name__ == "__main__":
    destino = "interfaz"
    if "--destino" in sys.argv:
        destino = sys.argv[sys.argv.index("--destino") + 1]
    primera = correr(destino)
    todo_bien = imprimir(primera)
    if "--dos-veces" in sys.argv:
        segunda = correr(destino)
        igual = firma(primera) == firma(segunda)
        print("\nSegunda corrida: " + ("mismos resultados" if igual else "RESULTADOS DISTINTOS"))
        todo_bien = todo_bien and igual
    sys.exit(0 if todo_bien else 1)
