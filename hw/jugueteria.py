payasos = 112
muñecas = 75
a = int(input("Ingrese el número de payasos: "))
b = int(input("Ingrese el número de muñecas: "))
peso_payasos = a * payasos
print(f"El peso total de los payasos es: {peso_payasos} gramos")
peso_muñecas = b * muñecas
print(f"El peso total de las muñecas es: {peso_muñecas} gramos")
peso_total = peso_payasos + peso_muñecas
print(f"El peso total del paquete es: {peso_total} gramos")