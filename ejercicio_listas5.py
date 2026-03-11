persona = {
    "nombre": "Ana",
    "edad": 25,
    "ciudad": "Bogotá"
}
print(persona["nombre"])

print(persona.get("edad"))
print(persona.get("telefono", "telefono dont exist"))
