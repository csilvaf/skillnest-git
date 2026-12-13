import logging
import unicodedata

from servicio import fundamentacion, seguridad
from servicio.contratos import Fragmento, exigir

logger = logging.getLogger("servicio")

MANUAL = [
    {"fuente": "manual_ps5.pdf", "palabras": ["apaga", "10 segundos", "azul", "ps5"], "texto": "Revisar sobrecalentamiento de APU o falla de fuente en PS5."},
    {"fuente": "esquematico_switch.pdf", "palabras": ["error", "usb-c", "encend", "switch"], "texto": "Medir integrados M92T36 y BQ24193 en Nintendo Switch."},
    {"fuente": "manual_pc.pdf", "palabras": ["pantallazo", "windows", "pc", "reinstalar"], "texto": "Revisar dump de memoria RAM o reinstalar Windows limpio."},
]
SIN_INFORMACION = "No encuentro informacion en el manual."
INSTRUCCION = "Responde usando todo el contexto. Si no alcanza, dilo."


def sin_tildes(texto: str) -> str:
    """Quita las tildes, escritas como letra o como signo suelto."""
    descompuesto = unicodedata.normalize("NFD", texto)
    return "".join(c for c in descompuesto if not unicodedata.combining(c))


def recuperar(pregunta: str) -> list[dict]:
    consulta = sin_tildes(pregunta.lower())
    return [
        {"fuente": e["fuente"], "texto": e["texto"]}
        for e in MANUAL
        if any(sin_tildes(p) in consulta for p in e["palabras"])
    ]


def construir_prompt(pregunta: str, fragmentos: list[dict]) -> str:
    contexto = "\n".join(f"- {f['texto']}" for f in fragmentos)
    return f"{INSTRUCCION}\nContexto:\n{contexto}\nPregunta: {pregunta}"


class ModeloSimulado:
    nombre = "simulado"

    def generar(self, prompt: str) -> str:
        resto = prompt.partition("Contexto:\n")[2].partition("\nPregunta:")[0]
        lineas = [ln[2:] for ln in resto.splitlines() if ln.startswith("- ")]
        if not lineas:
            return SIN_INFORMACION
        if "todo el contexto" in prompt:
            return " ".join(lineas)
        return lineas[0]


def empaquetar(texto: str, fragmentos: list[dict]) -> tuple[str, list[str]]:
    fuentes = []
    for f in fragmentos:
        if f["fuente"] not in fuentes:
            fuentes.append(f["fuente"])
    return texto, fuentes


def sin_fragmentos_sospechosos(fragmentos: list[dict]) -> list[dict]:
    """Descarta los fragmentos que traen ordenes entre los datos."""
    limpios = []
    for f in fragmentos:
        regla = seguridad.detectar_inyeccion(f["texto"])
        if regla:
            logger.warning("fragmento descartado regla=%s", regla)
        else:
            limpios.append(f)
    return limpios


def ejecutar(pregunta: str, modelo=None) -> tuple[str, list[str]]:
    modelo = modelo or ModeloSimulado()
    regla = seguridad.detectar_inyeccion(pregunta)
    if regla:
        logger.warning(
            "pregunta rechazada regla=%s longitud=%d",
            regla,
            len(pregunta),
        )
        return seguridad.RECHAZO, []
    fragmentos = recuperar(pregunta)
    exigir(list[Fragmento], fragmentos, "recuperar")
    fragmentos = sin_fragmentos_sospechosos(fragmentos)
    prompt = construir_prompt(pregunta, fragmentos)
    texto = modelo.generar(prompt)
    exigir(str, texto, "generar")
    texto = seguridad.limpiar_salida(texto, internos=[INSTRUCCION])
    problemas = fundamentacion.problemas_de_respaldo(
        texto, fragmentos, SIN_INFORMACION
    )
    if problemas:
        codigos = ",".join(codigo for codigo, _ in problemas)
        logger.warning("respuesta sin respaldo codigos=%s", codigos)
        return SIN_INFORMACION, []
    return empaquetar(texto, fragmentos)
