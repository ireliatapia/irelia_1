n = int(input("Ingrese un número para calcular su factorial: "))
if n < 0:
    print("No se puede calcular el factorial de un número negativo.")
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1
print(f"El factorial de {n} es {fact}")