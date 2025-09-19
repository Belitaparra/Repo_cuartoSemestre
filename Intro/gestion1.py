#condicionales, estructuras de control de flujo de datos
#que tiene como respuesta un valor o falso o verdadero

x=int(input("ingrese un numero: "))
if x>0:
    print("positivo")
elif x<0:
    print("negativo")
else :
    print("neutro")

#match: encadenamiento como switch case

estrato=2
match estrato:
    case 1:
        print("descuento del 50%")
    case 2:
        print("descuento del 40%")
    case 3:
        print("descuento 30%")


##solicite tres numeros al usuario y diga cual es el valor del medio de los tres numeros
print("ingrese 3 numeros:")
X=int(input("1: "))
Y=int(input("2: "))
Z=int(input("3: "))
#terminar