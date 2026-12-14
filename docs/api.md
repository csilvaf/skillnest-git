# Referencia de la API

Generado por `generar_api_md.py`: cada respuesta es la que el servicio devuelve. No se edita a mano.

Direccion base: `http://127.0.0.1:8000`

## GET /salud

Comprobar el servicio.

**Respuestas**

| Estado | Significado |
|---|---|
| 200 | Respuesta correcta. |

**Ejemplos**

#### E-01. El servicio esta listo

```
curl -s http://127.0.0.1:8000/salud
```

Respuesta: estado **200**.

```json
{
  "estado": "ok",
  "modelo_activo": "simulado",
  "entorno": "desarrollo",
  "modelo": "sin clave"
}
```

## POST /consultas

Consultar diagnóstico.

**Cuerpo (JSON)**

| Campo | Regla | Descripcion |
|---|---|---|
| `sintomas` | 3 a 500 caracteres | Síntomas del equipo, entre 3 y 500 caracteres. |

**Respuestas**

| Estado | Significado |
|---|---|
| 200 | Respuesta correcta. |
| 422 | Entrada invalida. |

**Ejemplos**

#### E-02. Una consulta que el manual responde

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"sintomas": "La consola PS5 se apaga a los 10 segundos"}'
```

Respuesta: estado **200**.

```json
{
  "respuesta": "Revisar sobrecalentamiento de APU o falla de fuente en PS5.",
  "fuentes": [
    "manual_ps5.pdf"
  ]
}
```

#### E-03. Una consulta que el manual no cubre

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"sintomas": "Mi licuadora no gira"}'
```

Respuesta: estado **200**.

```json
{
  "respuesta": "No encuentro informacion en el manual.",
  "fuentes": []
}
```

#### E-04. Falta el campo sintomas

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"question": "mi ps5 se apaga"}'
```

Respuesta: estado **422**.

```json
{
  "codigo": "entrada_invalida",
  "mensaje": "La peticion no cumple el formato esperado.",
  "campos": [
    {
      "campo": "sintomas",
      "problema": "Field required"
    }
  ]
}
```

## GET /tickets/{ticket_id}

Consultar estado de reparación.

**Parametro de ruta**

| Nombre | Regla | Descripcion |
|---|---|---|
| `ticket_id` | formato `^TKT-\d{4}$` | Identificador con formato TKT-0000. |

**Respuestas**

| Estado | Significado |
|---|---|
| 200 | Respuesta correcta. |
| 404 | El recurso no existe. |
| 422 | Entrada invalida. |

**Ejemplos**

#### E-05. Un ticket que existe

```
curl -s http://127.0.0.1:8000/tickets/TKT-1001
```

Respuesta: estado **200**.

```json
{
  "ticket_id": "TKT-1001",
  "estado": "en diagnóstico"
}
```

#### E-06. Un ticket que no existe

```
curl -s http://127.0.0.1:8000/tickets/TKT-9999
```

Respuesta: estado **404**.

```json
{
  "codigo": "no_encontrado",
  "mensaje": "No existe el ticket TKT-9999."
}
```

#### E-07. Un identificador mal formado

```
curl -s http://127.0.0.1:8000/tickets/1001
```

Respuesta: estado **422**.

```json
{
  "codigo": "entrada_invalida",
  "mensaje": "La peticion no cumple el formato esperado.",
  "campos": [
    {
      "campo": "ticket_id",
      "problema": "String should match pattern '^TKT-\\d{4}$'"
    }
  ]
}
```

## Formato de los errores

Todos los errores tienen la misma forma:

| Campo | Descripcion |
|---|---|
| `codigo` | Código estable del error. |
| `mensaje` | Explicación legible del error. |
| `campos` | Detalle por campo, si aplica. |
