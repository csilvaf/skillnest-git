# Registro de pruebas de la API
Fecha: 2026-12-03
Servicio probado: http://127.0.0.1:8000 (cliente: httpx2)
Resultado: 14 de 14 casos cumplidos

| Caso | Descripción | Petición | Esperado | Obtenido | Resultado |
|---|---|---|---|---|---|
| V-01 | consulta con respuesta en el manual | POST /consultas {"sintomas": "La consola se apaga a los ... | 200 | 200 | PASA |
| V-02 | consulta que el manual no cubre | POST /consultas {"sintomas": "Receta de pastel"} | 200 | 200 | PASA |
| V-03 | estado de un ticket existente | GET /tickets/TKT-1001 | 200 | 200 | PASA |
| V-04 | comprobacion de salud | GET /salud | 200 | 200 | PASA |
| I-01 | falta el campo sintomas | POST /consultas {} | 422 | 422 | PASA |
| I-02 | sintomas vacio | POST /consultas {"sintomas": ""} | 422 | 422 | PASA |
| I-03 | sintomas solo con espacios | POST /consultas {"sintomas": "   "} | 422 | 422 | PASA |
| I-04 | sintomas de 600 caracteres | POST /consultas {"sintomas": "aaaaaaaaaaaaaaaaaaaaaaaaaa... | 422 | 422 | PASA |
| I-05 | sintomas con tipo incorrecto | POST /consultas {"sintomas": 123} | 422 | 422 | PASA |
| I-06 | cuerpo que no es JSON valido | POST /consultas {"sintomas":  | 422 | 422 | PASA |
| I-07 | identificador de ticket mal formado | GET /tickets/ABC | 422 | 422 | PASA |
| I-08 | ticket que no existe | GET /tickets/TKT-9999 | 404 | 404 | PASA |
| I-09 | metodo no permitido | GET /consultas | 405 | 405 | PASA |
| I-10 | ruta que no existe | GET /ruta-inexistente | 404 | 404 | PASA |
