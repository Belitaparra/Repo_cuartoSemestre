valor=1000000
#presupuesto=int(input("ingrese su presupuesto: "))

def calculoPresupuesto(presupuesto):
    if presupuesto<valor:
        return 'no alcanza'
    
    sobra=valor-presupuesto
    return f'puede comprarlo y sobra{sobra}'

print(calculoPresupuesto(1200000))    
    
    
    
   