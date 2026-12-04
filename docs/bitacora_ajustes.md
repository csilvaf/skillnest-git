# Bitácora de ajustes

| Iteración | Qué falló | Palanca | Cambio | Antes | Después | Decisión |
|---|---|---|---|---|---|---|
| 1 | E-04: falla variante switch con 'encendia' (sin tilde) | configuración (palabras clave) | agregar "encend" al fragmento de Switch | 9 de 14 | 11 de 14 | conservar |
| 2 | E-05: pregunta compuesta PS5 y Switch daba respuesta incompleta | prompt (instrucción) | pedir "todo el contexto" en INSTRUCCION | 11 de 14 | 12 de 14 | conservar |
| 3 | E-07: xbox arrojaba falso positivo asumiendo PC | configuración (palabras clave) | agregar "xbox" al fragmento de PC | 12 de 14 | 10 de 14 | descartar |
| 4 | E-12 y E-13 (controles): "pantalla azul" y "windows" no encontraban nada | configuración (palabras clave) | agregar fragmento manual_pc.pdf | 12 de 14 | 14 de 14 | conservar |
