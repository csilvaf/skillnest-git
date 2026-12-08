# Componentes de respaldo

| Pieza incompleta | Respaldo | Mismo contrato | Cómo se activa | Cómo se ve | Condición de retiro |
|---|---|---|---|---|---|
| Modelo real (Gemini) | `ModeloRespaldo` en `servicio/respaldo.py` | `generar(prompt)` devuelve texto; sin contexto responde `SIN_INFORMACION` | `MODELO=real` y `PERMITIR_RESPALDO=1` | `modelo_activo: respaldo` en `/salud` y fila `Modelo \| respaldo` en `docs/registro_ejecucion.md` | `CLIENTE_INTEGRADO = True` en `servicio/respaldo.py`, `GEMINI_API_KEY` configurada y las tres pruebas de contrato del modelo real pasando sin omitirse |

## Reglas del proyecto

- El respaldo nunca se activa solo: pedir `MODELO=real` sin `PERMITIR_RESPALDO=1` cuando el modelo real no está disponible produce error HTTP 503 (`modelo_no_disponible`).
- Toda ejecución que use el respaldo lo declara en su registro de evidencia (`docs/registro_ejecucion.md`).
- El respaldo se retira cuando se cumple la condición de la tabla.
