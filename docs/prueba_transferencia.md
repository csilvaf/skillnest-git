# Prueba de transferencia

Fecha: 2026-12-13
Lector: Companero de curso, en Windows 11
Meta: llegar a la primera respuesta en 30 minutos o menos y sin preguntas.
Huella del registro: 838b3e4e389f

## Pasadas

| Pasada | Minutos | Preguntas al autor | Resultado |
|---|---|---|---|
| 1 | 34 | 2 | no cumple |
| 2 | 19 | 0 | cumple |

## Observaciones

| ID | Pasada | Momento | Que paso | Causa | Arreglo | Estado |
|---|---|---|---|---|---|---|
| T-01 | 1 | usar la API | Probo /tickets/TKT-1003 y recibio 404. No sabia que tickets existen. | documentacion | Tabla de tickets que existen en docs/api.md y una frase en el README. | resuelta |
| T-02 | 1 | usar la API | No entendio la diferencia entre modelo y modelo_activo en /salud. | documentacion | Tabla con el significado de los campos de /salud. | resuelta |
| T-03 | 1 | usar la API | En PowerShell, curl no acepto el cuerpo JSON. | entorno | Un ejemplo en Python, de una linea, junto a cada curl. | resuelta |
| T-04 | 1 | probar un error | Arranco con MODELO=real, recibio 503 y no hallo ese estado en docs/api.md. | documentacion | El 503 se declara en /salud y /consultas, con los ejemplos E-08 y E-09. | resuelta |
| T-05 | 1 | hacer preguntas | Pregunto "console shuts down" y el servicio no encontro respuesta. | producto | Se declara como limitacion: solo reconoce palabras clave en espanol. | declarada |
| T-06 | 1 | hacer preguntas | Pregunto "La maquina deja de andar de golpe" y no hubo respuesta: "maquina" no es una palabra clave. | producto | Es la misma limitacion: no entiende sinonimos. | declarada |
