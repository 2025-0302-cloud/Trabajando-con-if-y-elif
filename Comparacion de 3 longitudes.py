"""Solicita tres números que representan longitudes y determina si pueden formar un 
triángulo (la suma de dos lados debe ser mayor que el tercero)."""

print("Comparacion de 3 Longitudes")

a = int(input("Ingrese el primer numero: "))
b = int(input("Ingrese el segundo numero: "))
c = int(input("Ingrese el tercer numero: "))

if a + b > c and b + c > a and c + a > b:
    print("Se puede formar un triangulo.")
else:
    print("No se puede formar un triangulo.")