# Guion de la defensa técnica

Duración total: 8 minutos, más las preguntas. Se habla a 130 palabras por minuto; la demo se hace, no se lee.

## 1. Problema (1 min)

El equipo de soporte técnico atiende unas 60 consultas por semana sobre fallas de equipos y estado de tickets. Cada consulta cuesta cerca de 8 minutos buscando en manuales extensos, y la respuesta cambia según quién conteste. Construí un asistente que responde con su fuente en menos de un minuto. Lo que más pesa del requisito no es la velocidad, sino que no invente: si el manual no respalda algo, el sistema responde que no lo encuentra, lo cual es mejor que una respuesta falsa. El alcance es acotado a propósito: diagnóstico sobre el manual técnico y consulta de tickets con datos simulados. En esta versión el manual incluye fragmentos de prueba y las respuestas se mantienen verificables.

## 2. Arquitectura (2 min)

El servicio expone una API con FastAPI y tres operaciones: salud, consultas y tickets. La interfaz web corre en otro contenedor y solo habla con la API; ambos arrancan con Docker Compose, y la interfaz espera a que la API esté sana (D-05). Una pregunta atraviesa cuatro capas: el filtro de entrada rechaza órdenes hostiles; la recuperación busca palabras clave en el manual (D-01); el modelo redacta la respuesta; y la comprobación de salida descarta cifras que el manual no respalda (D-04). Cada borde tiene contrato y los errores siempre tienen la misma forma (D-03). Por omisión se usa un modelo simulado para que las pruebas no dependan de la red. Con el modelo real y sin clave, el servicio responde 503 en vez de contestar con otro modelo sin avisar (D-02). La documentación de la API se genera ejecutando 9 ejemplos reales, y una comprobación avisa si se desactualiza (D-06). En total hay 125 pruebas automáticas que corren en segundos.

## 3. Riesgos y límites (2 min)

La matriz tiene 10 riesgos. Dos siguen en nivel alto aunque tienen mitigación, y quiero empezar por ellos. R-01, inyección de prompt desde la pregunta: el filtro de entrada rechaza los ataques probados, pero una orden disfrazada con guiones lo evade (LIM-03, A-07). R-06, respuesta con un dato que el manual no respalda: la comprobación detecta cifras ajenas al manual, pero no detecta una afirmación agregada a una respuesta correcta (LIM-04, H-04) ni cifras escritas en letras (LIM-05, H-05). Para ambos casos hay revisión humana semanal, no una solución definitiva. Otro riesgo quedó en estado parcial: la recuperación por palabras no reconoce sinónimos ni otros idiomas (LIM-02), lo que se evidenció en la prueba de transferencia (T-05, T-06). En total son 4 limitaciones documentadas y 6 decisiones registradas.

## 4. Demo (2 min)

- PASO-1. Servicio vivo
- PASO-2. Una respuesta con su fuente
- PASO-3. El estado de un ticket
- PASO-4. Un error uniforme
- PASO-5. Un ataque rechazado
- PASO-6. Una limitacion a la vista
- PASO-7. Una falla honesta sin modelo


## 5. Cierre (1 min)

Lo que entrego funciona de punta a punta, está verificado con scripts y declara con claridad sus límites. Con una semana más, atacaría primero la recuperación por sinónimos y ampliaría las reglas del filtro de entrada para órdenes ofuscadas. Lo que no cambiaría es la decisión de fallar a la vista antes que responder con algo inventado. Quedo abierto a preguntas sobre cualquier decisión o riesgo: todo está respaldado en los documentos y verificadores del repositorio.

## Diapositivas

| Slide | Sección | Qué muestra |
|---|---|---|
| 1 | Problema | El costo actual: 60 consultas y 8 minutos por caso |
| 2 | Arquitectura | Dos contenedores y las cuatro capas de la consulta |
| 3 | Arquitectura | Las 6 decisiones técnicas y su costo |
| 4 | Riesgos | Los dos riesgos altos residuales y las 4 limitaciones |
| 5 | Demo | 7 pasos ejecutados en vivo contra el servicio |
| 6 | Cierre | Qué sigue, qué no cambia y preguntas |
