#bucles


##for i*i para multiplicar cada numero por si mismo
##se usa cuando se sabe cuanto se va a repetir un ciclo
for i in range(10):
    print(f"{i*i}")

##para delimitar 
for i in range(1,10):
    print(f"{i*i}")

#con tres parametros (siempore se cuenta un numero menos)
for i in range(100,0,-5):
    print(i)

#preguntar al usuario de cuando quiere que seas el ciclo, cuando dure y hasta que numero llegue
#terminar de tarea


##para una suma
#se saca el print con la identacion para que netreg al asuma total
suma=0
for i in range (1,21):
    suma+=i
print(f"total={suma}")

##bucle while, no se sabe cuantas veces se repetira sino las condiciones
num=-1
contador=0
while num!=0:
    num=int(input("ingrese un numero"))
    contador+=1

##else dentro del while
else:
    print("fin del programa")
print(f"ingreso {contador} cantidad de numeros")

#el programa inicia con un numero que empieza en cero, el usuario ingresa un numero,
#otro valor, otro valor a menos que sea menor que el anterior cierra el programa y al final
##debe decir cuantos numeros ingreso el usuario

anterior = 0
contador = 0

