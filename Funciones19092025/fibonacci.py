
n = int(input("¿Cuántos números de Fibonacci quieres? "))

fibonacci = []

if n >= 1:
    fibonacci.append(0)
if n >= 2:
    fibonacci.append(1)

for i in range(2, n):
    siguiente = fibonacci[i-1] + fibonacci[i-2]
    fibonacci.append(siguiente)

print("Serie de Fibonacci:")
print(fibonacci)