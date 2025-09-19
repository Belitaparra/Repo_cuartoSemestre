import random

n = int(input("¿Cuántos números quieres? "))
numeros = []

while len(numeros) < n:
    num = random.randint(1, 100)
    if num in numeros:
        print(f"El número {num} ya está en el arreglo")
    else:
        numeros.append(num)

print("\nArreglo sin repetir:")
print(numeros)