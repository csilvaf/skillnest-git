# Plan de Pruebas Parciales

| Componente | Entrada | Salida | Doble | Archivo | Defecto introducido | Detectado |
| --- | --- | --- | --- | --- | --- | --- |
| recuperar | síntomas (texto) | lista de {fuente, texto} | ninguno | tests/parciales/test_recuperar.py | clave 'texto' renombrada a 'contenido' | sí |
| construir_prompt | síntomas y fragmentos | texto del prompt | fragmentos escritos a mano | tests/parciales/test_prompt.py | el prompt pierde el contexto | sí |
| generar | texto del prompt | texto de la respuesta | modelo simulado | tests/parciales/test_modelo.py | devuelve un diccionario en lugar de texto | sí |
| empaquetar | texto y fragmentos | pareja (texto, fuentes sin repetir) | fragmentos escritos a mano | tests/parciales/test_empaquetar.py | repite las fuentes | sí |
| configuracion | variables de entorno | entorno, clave, estado del modelo | monkeypatch con valores falsos | tests/parciales/test_config.py | pedir la clave sin ella ya no falla | sí |
| consulta_ticket | identificador de ticket | estado (texto) o None | ninguno: datos simulados | tests/parciales/test_tickets.py | un ticket inexistente devuelve 'desconocido' | sí |
