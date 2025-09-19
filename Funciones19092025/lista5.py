import random

n = int(input("¿Cuántos números quieres? "))
numeros = []

if n > 0:
    num = random.randint(1, 8)
    numeros.append(num)
    print("Número agregado:", num)


for i in range(1, n):
   
    anterior = numeros[-1]
    limite_superior = min(anterior + 10, 100)  
    
    num = random.randint(anterior + 1, limite_superior)
    numeros.append(num)
    print("Número agregado:", num)

print("\nArreglo final:")
print(numeros)