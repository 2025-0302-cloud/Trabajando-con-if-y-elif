""""Pide al usuario que ingrese un número entero y determina si es par o impar. 
"""

print("Numero par o impar.")

a = int(input("Ingrese un numero: "))

if a % 2 == 0:
    print(a, "es par")
else:
    print(a, "es impar")