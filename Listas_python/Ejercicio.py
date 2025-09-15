import random  # Importamos la librería random para generar números aleatorios

# Generar una cantidad aleatoria entre 5 y 15 para el tamaño de la lista
cantidad = random.randint(5, 15)

vector = []  # Creamos una lista vacía llamada vector

# Llenamos la lista con números aleatorios entre 1 y 100
for i in range(cantidad):
    vector.append(random.randint(1, 100))  # Agregamos un número aleatorio a la lista

print("Lista generada:", vector)  # Mostramos la lista completa generada

# Pedimos al usuario que ingrese un número para buscar en la lista
numero_buscado = int(input("Ingresa el número que quieres buscar en la lista: "))

# Verificamos si el número ingresado está en la lista
if numero_buscado in vector:
    # Contamos cuántas veces aparece el número en la lista
    cantidad_repeticiones = vector.count(numero_buscado)
    
    # Creamos una lista con todas las posiciones (índices) donde aparece el número
    posiciones = [i for i, num in enumerate(vector) if num == numero_buscado]
    
    print(f"El número {numero_buscado} está en la lista.")  # Informamos que el número está
    print(f"Aparece {cantidad_repeticiones} vez/veces.")    # Decimos cuántas veces aparece
    print(f"Primera aparición en el índice: {posiciones[0]}")  # Mostramos la primera posición
    
    # Preguntamos al usuario si quiere ver todas las posiciones donde aparece el número
    ver_posiciones = input("¿Quieres ver todas las posiciones donde aparece? (s/n): ").lower()
    
    # Si el usuario responde 's', mostramos todas las posiciones
    if ver_posiciones == 's':
        print("Aparece en las posiciones:", posiciones)
else:
    # Si el número no está en la lista, informamos que no se encontró
    print(f"El número {numero_buscado} NO está en la lista.")
