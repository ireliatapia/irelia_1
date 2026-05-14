n = int(input("Ingrese la cantidad de estudiantes: "))
nombres = []
promedios = []
for i in range(1, n + 1):
    nombre_aux = input(f"Ingrese el nombre del estudiante {i}: ")
    nombres.append(nombre_aux)
    promedio_aux = float(input(f"Ingrese el promedio del estudiante {i}: "))
    promedios.append(promedio_aux)

print("Lista de estudiantes y promedios")
print("______________________________________________")
for i in range(1, n + 1):
    print(f"{i}.- {nombres[i-1]}: {promedios[i-1]}")