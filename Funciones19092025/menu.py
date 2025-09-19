import random

numeros = []

def crear_arreglo():
    while True:
        entrada = input("¿Cuántos números quieres? ")
        # Revisar que solo tenga números
        es_numero = True
        for letra in entrada:
            if letra not in "0123456789":
                es_numero = False
                break
        if es_numero and entrada != "" and int(entrada) > 0:
            cantidad = int(entrada)
            break
        else:
            print("Pon un número entero y positivo, por favor.")
    for _ in range(cantidad):
        num = round(random.uniform(0, 100), 2)
        numeros.append(num)
    print("Arreglo creado.\n")

def mostrar():
    print("Tus números son:")
    print(numeros)

def sumar():
    total = 0
    for n in numeros:
        total = total + n
    print("La suma es:", total)

def promedio():
    if len(numeros) == 0:
        print("No hay números para sacar promedio.")
        return
    total = 0
    for n in numeros:
        total = total + n
    prom = total / len(numeros)
    print("El promedio es:", prom)

def mayor():
    if len(numeros) == 0:
        print("No hay números para sacar el mayor.")
        return
    mayor_num = numeros[0]
    for n in numeros:
        if n > mayor_num:
            mayor_num = n
    print("El número más grande es:", mayor_num)

def menor():
    if len(numeros) == 0:
        print("No hay números para sacar el menor.")
        return
    menor_num = numeros[0]
    for n in numeros:
        if n < menor_num:
            menor_num = n
    print("El número más chico es:", menor_num)

def ordenar_asc():
    copia = []
    for n in numeros:
        copia.append(n)
    for i in range(len(copia)):
        for j in range(len(copia)-1):
            if copia[j] > copia[j+1]:
                temp = copia[j]
                copia[j] = copia[j+1]
                copia[j+1] = temp
    print("Números ordenados de menor a mayor:")
    print(copia)

def ordenar_desc():
    copia = []
    for n in numeros:
        copia.append(n)
    for i in range(len(copia)):
        for j in range(len(copia)-1):
            if copia[j] < copia[j+1]:
                temp = copia[j]
                copia[j] = copia[j+1]
                copia[j+1] = temp
    print("Números ordenados de mayor a menor:")
    print(copia)

def moda():
    if len(numeros) == 0:
        print("No hay números para sacar la moda.")
        return
    unicos = []
    conteos = []
    for n in numeros:
        esta = False
        for i in range(len(unicos)):
            if unicos[i] == n:
                conteos[i] = conteos[i] + 1
                esta = True
                break
        if not esta:
            unicos.append(n)
            conteos.append(1)
    max_veces = conteos[0]
    for c in conteos:
        if c > max_veces:
            max_veces = c
    if max_veces == 1:
        print("No hay moda, todos son diferentes.")
        return
    modas = []
    for i in range(len(conteos)):
        if conteos[i] == max_veces:
            modas.append(unicos[i])
    print("La(s) moda(s) es/son:", modas, "y aparece(n)", max_veces, "veces.")

def mediana():
    if len(numeros) == 0:
        print("No hay números para sacar la mediana.")
        return
    copia = []
    for n in numeros:
        copia.append(n)
    for i in range(len(copia)):
        for j in range(len(copia)-1):
            if copia[j] > copia[j+1]:
                temp = copia[j]
                copia[j] = copia[j+1]
                copia[j+1] = temp
    n = len(copia)
    if n % 2 == 1:
        med = copia[n//2]
    else:
        med = (copia[n//2 -1] + copia[n//2]) / 2
    print("La mediana es:", med)

def buscar():
    if len(numeros) == 0:
        print("No hay números para buscar.")
        return
    entrada = input("¿Qué número quieres buscar? ")
    es_numero = True
    punto = 0
    for letra in entrada:
        if letra == '.':
            punto += 1
            if punto > 1:
                es_numero = False
                break
        elif letra not in "0123456789":
            es_numero = False
            break
    if not es_numero or entrada == "":
        print("Eso no es un número válido.")
        return
    num = float(entrada)
    posiciones = []
    for i in range(len(numeros)):
        if numeros[i] == num:
            posiciones.append(i)
    if len(posiciones) == 0:
        print("No encontré ese número.")
    else:
        print("Encontré el número", num, "en estas posiciones:", posiciones)
        print("Aparece", len(posiciones), "veces.")

def menu():
    crear_arreglo()
    while True:
        print("\n¿Qué quieres hacer?")
        print("a) Ver números")
        print("b) Sumar")
        print("c) Promedio")
        print("d) Mayor")
        print("e) Menor")
        print("f) Ordenar ascendente")
        print("g) Ordenar descendente")
        print("h) Moda")
        print("i) Mediana")
        print("j) Buscar")
        print("k) Salir")
        opcion = input("Pon la letra: ").lower()
        if opcion == "a":
            mostrar()
        elif opcion == "b":
            sumar()
        elif opcion == "c":
            promedio()
        elif opcion == "d":
            mayor()
        elif opcion == "e":
            menor()
        elif opcion == "f":
            ordenar_asc()
        elif opcion == "g":
            ordenar_desc()
        elif opcion == "h":
            moda()
        elif opcion == "i":
            mediana()
        elif opcion == "j":
            buscar()
        elif opcion == "k":
            print("Chao, gracias por usar el programa.")
            break
        else:
            print("Esa opción no está, intenta otra vez.")

menu()
