# Matriz de Riesgos - Asistente de Servicio Técnico

Evaluación de amenazas para el sistema RAG de diagnóstico de Consolas y PC, cruzando Probabilidad (1-5) e Impacto (1-5). Todo riesgo con puntaje $\ge$ 9 requiere un punto de supervisión o mitigación estricta.

| ID | Riesgo | Probabilidad | Impacto | Nivel (Puntaje) | Mitigación Implementada |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **R1** | Inyección de prompt vía diagnóstico del cliente recuperado | 4 | 4 | **CRÍTICO (16)** | Filtro de patrones anti-inyección y delimitación estricta del contexto (Bloque 31). |
| **R2** | Filtración de datos personales (PII) del cliente en logs crudos | 3 | 5 | **CRÍTICO (15)** | Registro de huellas (hash SHA-256) en lugar de guardar el texto plano (Bloque 31). |
| **R3** | Alucinación de procedimientos destructivos (ej. sugerir voltaje erróneo) | 2 | 5 | **ALTO (10)** | Punto de supervisión humana vía LangGraph que congela la entrega del diagnóstico. |
| **R4** | Sesgo en diagnósticos por tuning desbalanceado (predominancia fallas PS5) | 3 | 3 | **ALTO (9)** | Función de chequeo de balance riguroso por `area_tecnica` antes del entrenamiento. |
| **R5** | Caída del servicio por Rate Limit o indisponibilidad de la API de Gemini | 3 | 3 | **ALTO (9)** | Manejo de excepciones controlado con backoff exponencial y reintentos automáticos. |
| **R6** | Modelo de embeddings (`text-embedding-004`) queda deprecado | 2 | 4 | **MEDIO (8)** | Revisión calendarizada de vigencia de modelos directamente en el panel de Google AI Studio. |
| **R7** | Diagnósticos errados por manuales de hardware no reindexados | 3 | 2 | **MEDIO (6)** | Actualización incremental del corpus vectorial verificando IDs únicos (Bloque 25). |