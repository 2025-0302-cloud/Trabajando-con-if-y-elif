"""Pide al usuario tres números y determina si son todos positivos, todos negativos, 
mixtos o si hay ceros. """

print("Clasificacion de numeros")

a = int(input("Ingrese el primer numero: "))
b = int(input("Ingrese el segundo numero: "))
c = int(input("Ingrese el tercer numero: "))

if a > 0 and b > 0 and c > 0:
    print("Todos los numeros son positivos.")
elif a < 0 and b < 0 and c < 0:
    print("Todos los numeros son negativos.")
elif a == 0 or b == 0 or c == 0:
    print("Hay ceros entre los tres numeros.")
else:
    print("Los numeros son mixtos.")