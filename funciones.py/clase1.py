#las funciones retornan cualquier tipo de dato 
#tienen un nombre
#son bloques de codigo
#es dodne se resuelve un problema: recibe entradas y genera salidas

#ejem: input; notas y outputs;promedio de notas
#input=parametros
#output;Tipo de dato de retorno


#inicia con la palabra reservada def
#promedio es el nombre de la función
#parentesis o lista de parametros entre l parentesis; inputs nombres
#la funcion genera una solucion para ser usada dentro del codigo
#return se refiere a entregar algo, sin el return imprimen
#la funcion empieza a existir cuando se llama y luego salta a la funcion como tal(salta de linea para imprimir)

#forma1

def promedio(n1,n2,n3):
    nota=(n1+n2+n3)/3
    return nota
    

#para usarla se llama la funcion por su nombre
#seguido de los parametros que se van a usar en la funcion (argumentos)
#se pone el print antes para que ejecute la funcion

print(promedio(4.0,5.0,3.2))


#forma2
#print("el promedio de sus notas es")

#def promedio(n1,n2,n3):
#    nota=(n1+n2+n3)/3
#    print("nota")

#promedio(4.0,5.0,3.2)

#recibe dos parametros que indican un principio y final y la funcion suma todos
# los numeros entre inicio y final

#nunca se cuenta el ultimo numero

def ciclo(inicio,fin):
    suma=0
    for i in range(inicio,fin,1):
        print(i)
        suma+= i

    for i in range(inicio,fin,-1):
        print(i)
        suma+-i
    return suma

print(ciclo(5,1))
