n1, n2, n3, n4 = map(int, input("Ingrese cuatro notas separadas por espacios: ").split())
prom = (n1 + n2 + n3 + n4)/4
if prom >= 60:
    print(f"El promedio es {prom}. El alumno aprobó.")
else:
    print(f"El promedio es {prom}. El alumno reprobó.")    