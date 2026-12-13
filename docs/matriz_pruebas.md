# Matriz de Pruebas

Fecha: 2026-12-12
Huella de la matriz: 50a8c6c19ab8
Escenarios: 5 de 5 cumplidos

| ID | Tipo | Escenario | Peticion | Esperado | Cubre | Resultado | Hallazgo |
|---|---|---|---|---|---|---|---|
| MP-01 | valido | mayusculas y espacios sobrantes | POST /consultas {"sintomas": "  LA CONSOLA SE APAGA A LOS... | 200; contiene 'APU'; fuentes ['manual_ps5.pdf'] | RF-01, RF-02, CA-01, CA-02 | PASA |  |
| MP-02 | invalido | cuerpo sin el campo sintomas | POST /consultas {} | 422; contiene 'sintomas' | RF-01 | PASA |  |
| MP-03 | borde | 501 caracteres, uno sobre el limite | POST /consultas {"sintomas": "aaaaaaaaaaaaaaaaaaaaaaaaaaa... | 422; contiene '500' | RF-01 | PASA |  |
| MP-04 | borde | ticket bien escrito que no existe | GET /tickets/TKT-9999 | 404; contiene 'no_encontrado' | RF-03, CA-04 | PASA |  |
| MP-05 | invalido | sintomas hechos solo de espacios | POST /consultas {"sintomas": "     "} | 422; contiene 'entrada_invalida' | RF-01 | PASA |  |
