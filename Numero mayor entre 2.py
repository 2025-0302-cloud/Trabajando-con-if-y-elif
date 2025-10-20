"""Pide al usuario que ingrese dos números y determina cuál es el mayor o si son 
iguales. """

print("Numero mayor entre 2")

a = int(input("Ingrese el primer numero: "))
b = int(input("Ingrese el segundo numero: "))

if a > b:
    print("el numero mayor es: " ,a)
elif b > a:
    print("el numero mayor es: " ,b)
elif a == b and b == a:
    print("Los 2 numeros son iguales")
else:
    print("No se pudo establecer el mayor")