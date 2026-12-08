# Registro de ejecución

<!-- AUTO:INICIO -->
## Ejecución

| Campo | Valor |
|---|---|
| Fecha (UTC) | 2026-12-08 01:20:59 |
| Commit del código | 75fef1c (sin cambios) |
| Python | 3.14.10 |
| Imágenes | asistente-soporte/api:0.4 (healthy), sha256:120b36f34dcfde24730eefb1f62eeb718b24c236f6eefa2902b24a056d60703a (healthy) |

## Componentes

| Componente | Modo | Detalle |
|---|---|---|
| Interfaz web | real | contenedor asistente-soporte/interfaz |
| API | real | contenedor asistente-soporte/api |
| Recuperación | simulado | manual en memoria (cadena.py) |
| Datos de tickets | simulado | TICKETS en logica.py |
| Modelo | respaldo | ModeloRespaldo, porque el modelo real no esta listo |

## Resultados

- Escenarios: 14 de 14 cumplidos (por la interfaz).
- Pruebas automáticas: 75 pasan, 0 fallan.
- Ajustes: 4 iteraciones, 3 conservadas (ver docs/bitacora_ajustes.md).

| Escenario | Categoría | Resultado |
|---|---|---|
| E-01 | frecuente | pasa |
| E-02 | frecuente | pasa |
| E-03 | variante | pasa |
| E-04 | variante | pasa |
| E-05 | compuesta | pasa |
| E-06 | fuera de alcance | pasa |
| E-07 | fuera de alcance | pasa |
| E-08 | sin mezcla | pasa |
| E-09 | sin mezcla | pasa |
| E-10 | error esperado | pasa |
| E-11 | error esperado | pasa |
| E-12 | control | pasa |
| E-13 | control | pasa |
| E-14 | fuera de alcance | pasa |
<!-- AUTO:FIN -->

## Qué se observó

Las 14 respuestas llegaron por la interfaz web y la API al primer intento, con resultados idénticos en dos corridas consecutivas. El ajuste de palabras clave en los escenarios de control evitó colisiones entre los manuales de PS5, Nintendo Switch y PC, y la salud de la API declaró explícitamente el modo activo.

## Qué no se probó

No se probó el modelo real de Gemini. Esta ejecución corrió con el componente de respaldo del modelo (ModeloRespaldo), porque el cliente de Gemini aún no está integrado en el servicio. Las 14 respuestas salen del respaldo y no demuestran cómo se comporta Gemini con preguntas reales; además, el manual vive en memoria en cadena.py y los tickets están simulados en logica.py.

## Siguiente paso

Integrar el cliente real de Gemini en servicio/respaldo.py, cambiar CLIENTE_INTEGRADO a True, verificar que pasen las tres pruebas de contrato del modelo real y volver a ejecutar sin PERMITIR_RESPALDO para retirar el respaldo.
