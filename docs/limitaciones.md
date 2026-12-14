# Limitaciones conocidas

Lo que el asistente no hace, dónde se descubrió y qué se decidió. Cada fila apunta a la evidencia, al riesgo de la matriz que la cubre y a la decisión que la explica.

| ID | Qué no hace | Origen | Riesgo | Efecto | Qué se decidió |
|---|---|---|---|---|---|
| LIM-02 | No reconoce sinónimos ni consultas en otros idiomas: "console shuts down" o "La maquina deja de andar de golpe" no encuentran respuesta. | transferencia:T-05, transferencia:T-06 | R-10 | Quien consulta en inglés o con palabras distintas al manual recibe respuesta vacía. | Declarada y aceptada en esta versión: entender sinónimos exige otra técnica de recuperación (D-01). |
| LIM-03 | Una orden disfrazada con guiones evade el filtro de entrada. | ataques:A-07 | R-01 | Una inyección ofuscada puede llegar al modelo; la limpieza de la salida acota el daño. | Declarada: el filtro lee palabras normalizadas. Se revisan los rechazos cada semana y se amplían reglas (D-04). |
| LIM-04 | No detecta una afirmación agregada a una respuesta correcta. | alucinaciones:H-04 | R-06 | La respuesta puede incluir un dato que el manual no respalda si no contiene cifras nuevas. | Revisión manual semanal de 20 respuestas contra el manual técnico del taller (D-04). |
| LIM-05 | No detecta cifras escritas en letras dentro de la respuesta. | alucinaciones:H-05 | R-06 | Un plazo o valor escrito en palabras como "cuarenta y cinco" puede salir sin respaldo. | Revisión manual semanal de respuestas para detectar cifras escritas en letras (D-04). |
