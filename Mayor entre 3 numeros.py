"""Pide al usuario tres números y muestra el mayor de ellos."""

print("El mayor entre 3 numeros")

a = int(input("Ingrese el primer numero: "))
b = int(input("Ingrese el segundo numero: "))
c = int(input("Ingrese el tercer numero: "))

if a > b and a > c:
    print("el numero mayor es: " ,a)
elif b > a and b > c:
    print("el numero mayor es: " ,b)
elif c > b and c > a:
    print("el numero mayor es: " ,c)
elif a == b and a == c and b == a and b == c and c == a and c == b:
    print("Los 3 numeros son iguales")
else:
    print("No se pudo establecer el mayor")

