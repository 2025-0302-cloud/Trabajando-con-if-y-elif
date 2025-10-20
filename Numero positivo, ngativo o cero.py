""""Escribe un programa que solicite un número al usuario y determine si es positivo, 
negativo o cero. """

print("Numero positivo, negativo o cero.")

a = float(input("Ingrese un numero: "))

if a > 0:
    print("El numero es positivo")
elif a < 0:
    print("El numero es negativo")
else:
    print("El numero es 0")