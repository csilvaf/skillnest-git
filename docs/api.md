# Referencia de la API

Generado por `generar_api_md.py`: cada respuesta es la que el servicio devuelve. No se edita a mano.

Direccion base: `http://127.0.0.1:8000`

## GET /salud

Comprobar el servicio.

**Respuestas**

| Estado | Significado |
|---|---|
| 200 | Respuesta correcta. |
| 503 | El modelo no esta disponible. |

**Campos de la respuesta**

| Campo | Significado |
|---|---|
| `estado` | ok si hay un modelo que pueda responder; error si no. |
| `modelo_activo` | Modelo que atiende ahora: simulado, real o respaldo. Con estado error, ninguno. |
| `entorno` | Valor de ENTORNO: desarrollo o produccion. |
| `modelo` | configurado si hay GEMINI_API_KEY; sin clave si no. |
| `motivo` | Solo con estado error: por que no hay modelo. |

**Ejemplos**

#### E-01. El servicio esta listo

```
curl -s http://127.0.0.1:8000/salud
```

En Windows PowerShell, si prefieres Python:

```
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/salud'); print(r.status_code, r.json())"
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

#### E-08. El servicio pide un modelo que no esta disponible

Se obtiene arrancando el servicio con `MODELO=real` y sin `GEMINI_API_KEY`.

```
curl -s http://127.0.0.1:8000/salud
```

En Windows PowerShell, si prefieres Python:

```
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/salud'); print(r.status_code, r.json())"
```

Respuesta: estado **503**.

```json
{
  "entorno": "desarrollo",
  "modelo": "sin clave",
  "estado": "error",
  "modelo_activo": "ninguno",
  "motivo": "falta GEMINI_API_KEY"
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
| 503 | El modelo no esta disponible. |

**Ejemplos**

#### E-02. Una consulta que el manual responde

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"sintomas": "La consola PS5 se apaga a los 10 segundos"}'
```

En Windows PowerShell, si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'sintomas': 'La consola PS5 se apaga a los 10 segundos'}); print(r.status_code, r.json())"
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

En Windows PowerShell, si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'sintomas': 'Mi licuadora no gira'}); print(r.status_code, r.json())"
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

En Windows PowerShell, si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'question': 'mi ps5 se apaga'}); print(r.status_code, r.json())"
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

#### E-09. Una consulta cuando el modelo no esta disponible

Se obtiene arrancando el servicio con `MODELO=real` y sin `GEMINI_API_KEY`.

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"sintomas": "La consola PS5 se apaga a los 10 segundos"}'
```

En Windows PowerShell, si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'sintomas': 'La consola PS5 se apaga a los 10 segundos'}); print(r.status_code, r.json())"
```

Respuesta: estado **503**.

```json
{
  "codigo": "modelo_no_disponible",
  "mensaje": "El modelo no esta disponible: falta GEMINI_API_KEY."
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

**Tickets que existen (datos simulados)**

| Ticket | Estado |
|---|---|
| `TKT-1001` | en diagnóstico |
| `TKT-1002` | reparado |

Cualquier otro ticket da 404.

**Ejemplos**

#### E-05. Un ticket que existe

```
curl -s http://127.0.0.1:8000/tickets/TKT-1001
```

En Windows PowerShell, si prefieres Python:

```
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/tickets/TKT-1001'); print(r.status_code, r.json())"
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

En Windows PowerShell, si prefieres Python:

```
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/tickets/TKT-9999'); print(r.status_code, r.json())"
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

En Windows PowerShell, si prefieres Python:

```
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/tickets/1001'); print(r.status_code, r.json())"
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
