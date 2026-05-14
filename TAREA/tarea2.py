a, b = map(int, input("Ingrese dos números separados por espacios: ").split())
resultado = a + b
if resultado > 10: 
    print(f"La suma de {a} y {b} es mayor que 10: {resultado}")
else:
    print(f"La suma de {a} y {b} es menor a 10.")