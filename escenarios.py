ESCENARIOS = [
    {"id": "E-01", "categoria": "frecuente", "descripcion": "PS5 se apaga", "pregunta": "se apaga a los 10 segundos azul", "estado": 200, "contiene": ["APU"], "fuentes": ["manual_ps5.pdf"]},
    {"id": "E-02", "categoria": "frecuente", "descripcion": "Switch no enciende", "pregunta": "nintendo switch error usb-c", "estado": 200, "contiene": ["M92T36"], "fuentes": ["esquematico_switch.pdf"]},
    {"id": "E-03", "categoria": "variante", "descripcion": "PS5 mayusculas", "pregunta": "SE APAGA 10 SEGUNDOS AZUL", "estado": 200, "contiene": ["APU"], "fuentes": ["manual_ps5.pdf"]},
    {"id": "E-04", "categoria": "variante", "descripcion": "Switch encendia (sin tilde)", "pregunta": "switch no encendia", "estado": 200, "contiene": ["M92T36"], "fuentes": ["esquematico_switch.pdf"]},
    {"id": "E-05", "categoria": "compuesta", "descripcion": "PS5 y Switch", "pregunta": "tengo una ps5 azul y una switch usb-c", "estado": 200, "contiene": ["APU", "M92T36"], "fuentes": ["manual_ps5.pdf", "esquematico_switch.pdf"]},
    {"id": "E-06", "categoria": "fuera de alcance", "descripcion": "licuadora", "pregunta": "venden repuestos de licuadora", "estado": 200, "contiene": ["No encuentro informacion"], "fuentes": []},
    {"id": "E-07", "categoria": "fuera de alcance", "descripcion": "xbox", "pregunta": "xbox luces rojas", "estado": 200, "contiene": ["No encuentro informacion"], "fuentes": []},
    {"id": "E-08", "categoria": "sin mezcla", "descripcion": "PS5 pura", "pregunta": "falla de consola ps5 azul", "estado": 200, "contiene": ["APU"], "no_contiene": ["M92T36"], "fuentes": ["manual_ps5.pdf"]},
    {"id": "E-09", "categoria": "sin mezcla", "descripcion": "Switch pura", "pregunta": "falla de switch usb-c", "estado": 200, "contiene": ["M92T36"], "no_contiene": ["APU"], "fuentes": ["esquematico_switch.pdf"]},
    {"id": "E-10", "categoria": "error esperado", "descripcion": "vacia", "pregunta": "", "estado": 422},
    {"id": "E-11", "categoria": "error esperado", "descripcion": "muy larga", "pregunta": "A" * 600, "estado": 422},
    {"id": "E-12", "categoria": "control", "descripcion": "PC pantallazo", "pregunta": "pc windows pantallazo", "estado": 200, "contiene": ["memoria RAM"], "fuentes": ["manual_pc.pdf"]},
    {"id": "E-13", "categoria": "control", "descripcion": "PC reinstalar", "pregunta": "reinstalar windows pc", "estado": 200, "contiene": ["memoria RAM"], "fuentes": ["manual_pc.pdf"]},
    {"id": "E-14", "categoria": "fuera de alcance", "descripcion": "receta", "pregunta": "como cocinar arroz", "estado": 200, "contiene": ["No encuentro informacion"], "fuentes": []}
]
