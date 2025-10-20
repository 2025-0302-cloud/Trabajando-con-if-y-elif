"""Solicita al usuario un año y determina si es bisiesto o no. (Es bisiesto si es divisible 
por 4, pero no por 100, salvo que también sea divisible por 400)."""

print("Verificacion de año biciesto")

a = int(input("Ingrese un año: "))

if a % 4 == 0:
    if a % 400 == 0:
        print("El año es bisiesto.")
    elif a % 100 == 0:
        print("El año no es bisiesto.")
    else:
        print("El año es bisiesto.")
else:
    print("El año no es bisiesto.")