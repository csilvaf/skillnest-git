from servicio.contratos import Fragmento, exigir

MANUAL = [
    {"fuente": "manual_ps5.pdf", "palabras": ["apaga", "10 segundos", "azul", "ps5"], "texto": "Revisar sobrecalentamiento de APU o falla de fuente en PS5."},
    {"fuente": "esquematico_switch.pdf", "palabras": ["error", "usb-c", "encend", "switch"], "texto": "Medir integrados M92T36 y BQ24193 en Nintendo Switch."},
    {"fuente": "manual_pc.pdf", "palabras": ["pantallazo", "windows", "pc", "reinstalar"], "texto": "Revisar dump de memoria RAM o reinstalar Windows limpio."}
]
SIN_INFORMACION = "No encuentro informacion en el manual."
INSTRUCCION = "Responde usando todo el contexto. Si no alcanza, dilo."

def recuperar(pregunta: str) -> list[dict]:
    consulta = pregunta.lower()
    return [{"fuente": e["fuente"], "texto": e["texto"]} for e in MANUAL if any(p in consulta for p in e["palabras"])]

def construir_prompt(pregunta: str, fragmentos: list[dict]) -> str:
    contexto = "\n".join(f"- {f['texto']}" for f in fragmentos)
    return f"{INSTRUCCION}\nContexto:\n{contexto}\nPregunta: {pregunta}"

class ModeloSimulado:
    nombre = "simulado"

    def generar(self, prompt: str) -> str:
        resto = prompt.partition("Contexto:\n")[2].partition("\nPregunta:")[0]
        lineas = [ln[2:] for ln in resto.splitlines() if ln.startswith("- ")]
        if not lineas: return SIN_INFORMACION
        if "todo el contexto" in prompt: return " ".join(lineas)
        return lineas[0]

def empaquetar(texto: str, fragmentos: list[dict]) -> tuple[str, list[str]]:
    fuentes = []
    for f in fragmentos:
        if f["fuente"] not in fuentes: fuentes.append(f["fuente"])
    return texto, fuentes

def ejecutar(pregunta: str, modelo=None) -> tuple[str, list[str]]:
    modelo = modelo or ModeloSimulado()
    fragmentos = recuperar(pregunta)
    exigir(list[Fragmento], fragmentos, "recuperar")
    prompt = construir_prompt(pregunta, fragmentos)
    texto = modelo.generar(prompt)
    exigir(str, texto, "generar")
    return empaquetar(texto, fragmentos)
