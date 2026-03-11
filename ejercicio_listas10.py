estudiantes = [
    {"nombre": "Luis", "nota": 4.5},
    {"nombre": "Marta", "nota": 3.8},
    {"nombre": "Carlos", "nota": 4.2}
]

for nombre in estudiantes:
    print(nombre["nombre"])  ## mostrar valores de una misma clave


nota_promedio = sum(i['nota'] for i in estudiantes)/len(estudiantes)  # sumar los valores de una misma clave
print(f"{nota_promedio:.2f}")

for n in estudiantes:
    if n["nota"]>4.0:
        print(n["nombre"],n["nota"])


for a in estudiantes:
    valor += (a["nota"])
    print(valor) 



