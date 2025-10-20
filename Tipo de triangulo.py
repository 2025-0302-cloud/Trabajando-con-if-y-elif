"""Pide tres longitudes y determina si el triángulo es equilátero, isósceles o escaleno."""

print("Tipo de triangulo")

a = int(input("Ingrese la primera longitud: "))
b = int(input("Ingrese la segunda longitud: "))
c = int(input("Ingrese la tercera longitud: "))

if a == b == c:
    print("Equilatero.")
elif a == b or b == c or a == c:
    print("Isosceles.")
else:
    print("Escaleno.")