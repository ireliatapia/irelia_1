limite = int(input("Ingrese un número para mostrar los pares desde 0: "))
print(f"Los números pares desde 0 hasta {limite} son:")
for i in range (0, limite + 1, 2):
    if i < limite - 1  :
        print(i, end=", ")
    else:        
        print(i) 

