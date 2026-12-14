# Decisiones de arquitectura

Cada decisión dice qué se decidió, por qué, qué se descartó y qué cuesta. El README las resume; aquí está el detalle.

## D-01 Recuperación por palabras clave, sin embeddings

- **Estado:** vigente
- **Contexto:** El manual de la API es pequeño y el servicio debe dar resultados repetibles, sin red ni claves, para poder probarlo en frío.
- **Decisión:** Se recuperan los fragmentos que contienen palabras clave, comparadas sin tildes ni mayúsculas, en la consulta de síntomas.
- **Alternativas descartadas:** Búsqueda por embeddings en la API: exige un modelo externo y red que las pruebas no deben necesitar. Búsqueda de texto completo con motor externo: agrega infraestructura sin resolver la semántica.
- **Costo:** No reconoce sinónimos ni consultas en otros idiomas; depende de coincidencias léxicas. Lo declara LIM-02.

## D-02 Modelo simulado por omisión, y falla a la vista

- **Estado:** vigente
- **Contexto:** Las pruebas y las demostraciones no pueden depender de un servicio externo, y un modelo caído no debe contestar con otro sin avisar.
- **Decisión:** MODELO vale simulado por omisión. Con MODELO=real y sin modelo disponible, el servicio responde 503. El respaldo solo actúa si PERMITIR_RESPALDO=1, y /salud informa cuál atiende.
- **Alternativas descartadas:** Caer siempre al simulado: oculta fallos y entrega respuestas que nadie pidió. Exigir siempre el modelo real: impide ejecutar el proyecto sin clave de API.
- **Costo:** Quien pide el modelo real sin clave ni respaldo recibe un error 503 en vez de una respuesta, y el cliente real aún no está integrado (docs/respaldos.md).

## D-03 Un contrato en cada borde y errores uniformes

- **Estado:** vigente
- **Contexto:** La entrada del usuario no es de fiar y los componentes de la cadena deben fallar de forma que se pueda diagnosticar.
- **Decisión:** Pydantic valida los síntomas y el identificador de ticket; cada componente valida lo que recibe y devuelve; todos los errores tienen codigo, mensaje y campos, sin repetir el valor enviado.
- **Alternativas descartadas:** Validar solo en la ruta: un componente defectuoso pasaría datos malos al siguiente. Mensajes de error libres: cada ruta fallaría distinto y los clientes no podrían depender de ellos.
- **Costo:** Más código de validación en cada componente y mensajes de Pydantic en inglés, como se ve en el ejemplo E-04 de docs/api.md.

## D-04 Defensa en capas, no solo un prompt

- **Estado:** vigente
- **Contexto:** Un filtro único se evade, y una instrucción en el prompt no obliga al modelo a obedecerla.
- **Decisión:** Un filtro revisa la entrada, otro los fragmentos recuperados y otro la salida; además se descarta la respuesta que no se apoya en el manual. Los registros guardan longitudes y conteos, nunca el texto de la consulta.
- **Alternativas descartadas:** Solo instrucciones en el prompt: el modelo puede ignorarlas. Solo filtro de entrada: una orden escondida en un fragmento del manual lo atraviesa.
- **Costo:** Las reglas leen palabras y no ven una orden disfrazada con guiones ni una afirmación sutil sin cifras. Lo declaran LIM-03, LIM-04 y LIM-05, con revisión manual semanal.

## D-05 Dos contenedores: API e interfaz

- **Estado:** vigente
- **Contexto:** La interfaz web es una pieza de demostración y no debe poder tocar el modelo ni la clave de API.
- **Decisión:** api e interfaz son dos servicios separados en compose.yaml. La interfaz solo llama a la API por la red interna.
- **Alternativas descartadas:** Una sola imagen con todo: la interfaz heredaría acceso al entorno y a la clave. Una página estática servida por la API: no ejercita la comunicación entre servicios.
- **Costo:** Dos imágenes que mantener y un arranque coordinado que debe esperar a que la API esté sana.

## D-06 La documentación de la API se genera y se comprueba

- **Estado:** vigente
- **Contexto:** Un documento escrito a mano se desactualiza con el servicio sin que nadie lo note.
- **Decisión:** docs/api.md se genera ejecutando ejemplos reales contra la aplicación, y python generar_api_md.py --comprobar avisa si está viejo.
- **Alternativas descartadas:** Escribir la referencia a mano: envejece en silencio. Usar solo /docs de FastAPI: no muestra casos reales, errores 503 ni los tickets de ejemplo.
- **Costo:** Cada operación nueva exige al menos un ejemplo ejecutable, y lo que no sale del contrato OpenAPI, como los campos de /salud, se mantiene en ejemplos_api.py.
