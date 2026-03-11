persona = {
    "nombre": "Ana",
    "edad": 25,
    "ciudad": "Bogotá"
}
persona["profesion"]=3
persona["edad"]=24
eliminated=persona.pop("ciudad")

print(persona)
print(f"{eliminated} has been eliminated")