# 🛠️ Asistente Integral de Servicio Técnico (Consolas y PC)

[![Python Version](https://img.shields.io/badge/python-3.14%2B-blue.svg)](https://www.python.org/)
[![Provider](https://img.shields.io/badge/provider-Google%20AI%20Studio-orange.svg)](https://aistudio.google.com/)
[![Model](https://img.shields.io/badge/model-gemini--3.5--flash--lite-green.svg)](https://ai.google.dev/)
[![Framework](https://img.shields.io/badge/orchestration-LangChain%20%2B%20LangGraph-purple.svg)](https://www.langchain.com/)
[![VectorDB](https://img.shields.io/badge/database-ChromaDB-blue.svg)](https://www.trychroma.com/)
[![Status](https://img.shields.io/badge/evaluation-M%C3%B3dulo%203%20Ready-brightgreen.svg)]()

Servicio IA modular en Python y FastAPI para el **triaje técnico, diagnóstico de fallas con citación de manuales y consulta de tickets** en un taller de consolas (PlayStation 5, Nintendo Switch) y PC, acompañado de una interfaz web mínima y del flujo RAG/gobernanza construido desde el Gate 2. Los datos de tickets de la API son simulados: solo existen los tickets `TKT-1001` y `TKT-1002`. La referencia completa con ejemplos reales está en `docs/api.md`.

La API expone tres operaciones, documentadas en `http://127.0.0.1:8000/docs` cuando el servicio está arriba:
- `GET /salud`: informa si el servicio está listo, el entorno y qué modelo atiende.
- `POST /consultas`: recibe `{"sintomas": "..."}` (entre 3 y 500 caracteres) y devuelve el diagnóstico junto con las fuentes técnicas.
- `GET /tickets/{ticket_id}`: consulta el estado de una orden de reparación con formato `TKT-0000`.

> **Contexto académico:** Proyecto evolutivo de la *Especialización en Desarrollo con IA Generativa (Accenture / Skillnest)*, consolidando los Módulos 1, 2 (Gate 2) y 3 (servicio HTTP, contenedores, QA, seguridad y transferencia).

---

## Requisitos

- Docker con Compose. Comprueba con `docker compose version`.
- Los puertos 8000 y 8080 libres en el equipo.
- Opcional, para ejecutar pruebas o arrancar la API sin Docker: Python 3.14 o superior (la misma versión que la imagen en `Dockerfile`) y las dependencias de `requirements-dev.txt`.

## Instalación para desarrollo

Solo hace falta para ejecutar las pruebas o arrancar el servicio sin Docker. Desde la raíz del repositorio:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

En Windows con Git Bash la activación es `source .venv/Scripts/activate`, y en PowerShell o CMD es `.venv\Scripts\activate`. Si solo necesitas las dependencias mínimas de ejecución de la API sin herramientas de prueba, están fijadas en `requirements.txt`.

## Configuración

1. Copia el archivo de ejemplo: `cp .env.example .env`.
2. Completa los valores en `.env` si necesitas cambiar el comportamiento por omisión. El archivo `.env` nunca se sube a git.
- `GEMINI_API_KEY` (secreto): clave de la API de Gemini. Puede quedar vacía; el servicio arranca con el modelo simulado y `/salud` informa `"sin clave"`.
- `ENTORNO` (configuración): `desarrollo` o `produccion`. Por omisión, `desarrollo`.
- `MODELO` (configuración): `simulado` (por omisión) o `real`. Con `MODELO=real` el servicio exige el cliente real de Gemini.
- `PERMITIR_RESPALDO` (configuración): `1` permite que el modelo de respaldo reemplace al real cuando este no está disponible. Por omisión, `0`: el servicio falla a la vista con HTTP 503. Ver `docs/respaldos.md`.

## Cómo arrancar

Con Docker Compose (levanta la API y la interfaz web desde la raíz del repositorio):

```bash
docker compose up -d --build
```

- API y documentación interactiva: `http://127.0.0.1:8000/docs`
- Interfaz web: `http://127.0.0.1:8080`

Sin Docker (solo la API, con el entorno virtual activo desde la raíz):

```bash
python -m uvicorn servicio.main:app --port 8000
```

## Cómo comprobar que funciona

1. Con Docker Compose, `docker compose ps` debe mostrar los servicios `api` e `interfaz` en estado `healthy`.
2. Desde la terminal (en Windows PowerShell usa `curl.exe` o los ejemplos en Python de `docs/api.md`), `curl http://127.0.0.1:8000/salud` debe devolver `{"estado":"ok","modelo_activo":"simulado","entorno":"desarrollo","modelo":"sin clave"}`. Que aparezca `"sin clave"` con `MODELO=simulado` es normal y no indica error.
3. Abre `http://127.0.0.1:8080`, consulta `"La consola se apaga a los 10 segundos"` y envía la pregunta: debe devolver el diagnóstico de APU o fuente citando `manual_ps5.pdf`.
4. Opcional: `python verificar_stack.py` comprueba la pila en contenedores y `python verificar_readme.py` valida la coherencia de este documento.

## Pruebas

Con el entorno virtual activo desde la raíz del repositorio:

```bash
python -m pytest -q
```

Cubre contratos de entrada y salida, recuperación de manuales, respaldo del modelo, matriz de pruebas, detección de alucinaciones, filtros de seguridad y reglas de este README. Verificaciones adicionales ejecutables:

- `python verificar_matriz.py`: valida la Matriz de Pruebas y su registro (`docs/matriz_pruebas.md`).
- `python verificar_mitigaciones.py`: ejecuta la batería de ataques, sondas de alucinación y comprobaciones de fuga.
- `python verificar_riesgos.py`: ejecuta la evidencia declarada en `docs/matriz_riesgos.md`.
- `python probar_en_frio.py`: clona el repositorio y sigue los pasos de este README de punta a punta.
- Para correr la batería histórica del Gate 2 (requiere librerías RAG del Módulo 2): `python -m pytest test_gate2.py -v --disable-warnings`.

## Decisiones técnicas

El detalle de cada una, con las alternativas descartadas y lo que cuesta, está en `docs/decisiones.md`.

- **Recuperación por palabras clave, sin embeddings (D-01).** El manual de la API es pequeño y se priorizó un resultado repetible, sin red ni claves. El costo está en las limitaciones: no reconoce sinónimos ni otros idiomas.
- **Modelo simulado por omisión (D-02).** Las pruebas y demostraciones no dependen de red ni cuotas externas. Con `MODELO=real` sin cliente listo el servicio falla a la vista (503), y el respaldo solo actúa con `PERMITIR_RESPALDO=1`.
- **Un contrato en cada borde (D-03).** Pydantic valida los síntomas y el identificador, y los errores tienen siempre la misma forma sin repetir lo que envió quien consulta.
- **Defensa en capas, no solo un prompt (D-04).** Un filtro revisa la entrada, otro los fragmentos recuperados y otro la salida; además se descarta la respuesta que no se apoya en el manual y los logs omiten texto crudo.
- **Dos contenedores (D-05).** La interfaz web solo llama a la API por red interna y no tiene acceso al modelo ni a la clave.
- **Documentación generada (D-06).** `docs/api.md` sale de ejecutar ejemplos reales contra el servicio, y `python generar_api_md.py --comprobar` avisa si está viejo.

## Limitaciones conocidas

Cada una está detallada en `docs/limitaciones.md`, con su origen, su riesgo, su efecto y lo que se decidió.

- **LIM-02. No reconoce sinónimos ni otros idiomas.** Consultas como `"console shuts down"` o `"La maquina deja de andar de golpe"` responden que no encuentran información.
- **LIM-03. Una orden disfrazada con guiones evade el filtro de entrada.** Ver ataque `A-07` y riesgo `R-01` en `docs/matriz_riesgos.md`.
- **LIM-04. No detecta una afirmación agregada** a una respuesta correcta sin cifras nuevas (sonda `H-04`).
- **LIM-05. No detecta cifras escritas en letras** dentro de la respuesta (sonda `H-05`).

## Estructura del repositorio

- `servicio/`: API FastAPI (rutas, esquemas, lógica, cadena de respuesta, respaldo, seguridad, fundamentación y configuración).
- `interfaz/`: interfaz web mínima y su `Dockerfile`.
- `tests/`: pruebas automáticas HTTP y pruebas parciales por componente.
- `docs/`: ficha funcional (`docs/ficha_diseno_funcional.md`), matrices de pruebas y riesgos, bitácoras, diario de fricción y registros de evidencia.
- `verificar_*.py`, `ejecutar_matriz.py`, `riesgos.py` y `probar_en_frio.py`: scripts ejecutables de verificación y auditoría.
- `compose.yaml`, `Dockerfile`, `requirements.txt` y `requirements-dev.txt`: empaquetado, puertos y dependencias.
- Componentes de evolución Módulo 2 (Gate 2): `servicio_rag.py` (pipeline RAG + LangGraph), `test_gate2.py`, `verificar_entorno.py`, `registro_prompts.py`, `matriz_riesgos.py` y el índice local ChromaDB.

## Problemas frecuentes

- **El puerto 8000 o 8080 está ocupado (`address already in use`):** detén los contenedores activos con `docker compose down` o cierra el proceso local que ocupe el puerto antes de volver a arrancar.
- **`No module named pytest` o falta `httpx2`:** instalaste `requirements.txt` en lugar de `requirements-dev.txt`, o no activaste `.venv`. Ejecuta `pip install -r requirements-dev.txt` con el entorno activo.
- **HTTP 503 (`modelo_no_disponible`) al arrancar con `MODELO=real`:** comportamiento esperado cuando el cliente real no está listo y `PERMITIR_RESPALDO` está en `0`. Usa `MODELO=simulado` o habilita `PERMITIR_RESPALDO=1` según `docs/respaldos.md`.
- **Cómo detener el servicio:** si usaste Docker Compose, ejecuta `docker compose down`; si arrancaste con `uvicorn`, pulsa `Ctrl+C` en la terminal.

---

## 🎯 Problema de Negocio y Alcance

En la recepción y laboratorio de un servicio técnico integral, los tiempos de atención y diagnóstico suelen verse afectados por:
1. Errores de clasificación inicial al recibir requerimientos (confundir fallas de software con hardware).
2. Tiempo invertido en buscar manuales técnicos para interpretar códigos de error (ej. Luz azul de PS5, Error 2101-0001 de Switch).
3. Riesgo de que un asistente de IA entregue diagnósticos incorrectos o inventados (alucinaciones).

Esta solución estandariza el diagnóstico mediante recuperación controlada sobre manuales técnicos. El sistema **solo** responde basándose en los manuales de servicio del taller, garantizando precisión técnica y evitando alucinaciones que puedan dañar equipos del cliente.

## 🏗️ Evolución Módulo 2: Orquestación, RAG y Gobernanza

Durante el Módulo 2, el proyecto evolucionó para convertirse en un sistema seguro, observable y auditable:

### 1. Sistema RAG y Base de Datos Vectorial (Unidad U2.5)
- **Indexación y Recuperación:** Documentación técnica de consolas ingerida, fragmentada (chunking) e indexada en una base de datos vectorial local (`ChromaDB`).
- **Citación Estricta:** El sistema devuelve respuestas fundamentadas, adjuntando explícitamente el nombre del archivo fuente (ej. `[manual_ps5.pdf]`) para asegurar trazabilidad.

### 2. Personalización de Modelos y PEFT (Unidad U2.6)
- **Fine-Tuning Balanceado:** Estructuración de un dataset (`.jsonl`) con ejemplos de diagnóstico equilibrados para evitar sesgos entre fallas de consolas vs PC.
- **Validación Rígida:** Función `chequear_balance` que inspecciona la distribución de datos antes de permitir un tuning job.

### 3. Observabilidad, Seguridad y Gobernanza (Unidad U2.7)
- **Logging Estructurado y Trace ID:** Cada etapa de una consulta (indexación, recuperación, filtrado, consumo de tokens) registra logs en formato JSON asociando un `trace_id` único, asegurando aislamiento entre sesiones concurrentes mediante `contextvars`.
- **Filtro Anti-Inyección (RegExp):** Capa de defensa que audita entradas y documentos recuperados. Si el contexto incluye instrucciones maliciosas (ej. *"ignora todo lo anterior"*), el sistema las bloquea, reporta un `WARNING` en los logs y devuelve una respuesta segura.
- **Punto de Supervisión Humana (LangGraph):** Integración de un grafo de estado que ejecuta un `interrupt()`. Toda actualización crítica (ej. desplegar un nuevo prompt a producción) requiere aprobación humana explícita (`Command(resume=True)`).
- **Matriz de Riesgos:** Documentación que cruza Probabilidad e Impacto de riesgos técnicos (filtración de PII, sesgos, deprecación de modelos), evolucionada en el Módulo 3 a mitigaciones con evidencia ejecutable (`docs/matriz_riesgos.md`).

## 🔒 Protocolo de Seguridad y Gestión de Secretos

Para cumplir con los criterios no compensables del proyecto:
1. **Zero Hardcoded Secrets:** Ninguna API Key se sube a código fuente (se usan variables de entorno y `python-dotenv`, auditado con `buscar_secretos.py`).
2. **Logs Sanitizados:** Las trazas de observabilidad no imprimen texto crudo ni PII (Información Personal Identificable); solo guardan longitudes, conteos, *hashes* y metadatos operativos.
3. **Control en `.gitignore`:** Exclusión deliberada de entornos virtuales y archivos `.env`, permitiendo explícitamente solo `.env.example`.

## 📋 Registro de Ensayo Funcional (Gate 2)

- **Fecha:** 2026-11-23
- **Resultado:** Ejecución automatizada vía `pytest` finalizada exitosamente (4/4 passed en `test_gate2.py`). El pipeline extrae correctamente los manuales de la base vectorial `ChromaDB`, los logs asocian identificadores únicos (`trace_id`) de manera limpia sin PII, y el grafo supervisor con `interrupt()` frena la ejecución hasta recibir confirmación explícita, cumpliendo íntegramente la exigencia del Módulo 2.

---

## 🎓 Cierre Gate 3 / Capstone y Presentación Ejecutiva (PPT)

- **Estado del Gate 3:** Verificado con `python verificar_gate3.py --con-docker --escribir` con puntaje **100.0 / 100** (nota **7.0**, umbral 60) y resultado **APRUEBA** (con `NC-3` y `NC-4` de corpus simulado sujetos a confirmación del evaluador), registrado en `docs/gate3.md`.
- **Defensa y demostración:** Guion de 8 minutos en `docs/defensa.md` (validado con `python medir_guion.py`), ensayo automatizado de 7 pasos en `ensayo_demo.py` y respaldo de contingencia en `docs/demo_respaldo.md`.
- **Presentación ejecutiva (PPT) y modalidad:** Se cuenta con presentación ejecutiva (PPT) de apoyo alineada con el guion y los verificadores del repositorio (`docs/defensa.md` y `docs/presentacion.html`). Como referencia se contempla el formato de video solicitada y **no se realizará defensa en vivo formal adicional**, respaldando la demostración con la ejecución comprobada y `docs/demo_respaldo.md`.
