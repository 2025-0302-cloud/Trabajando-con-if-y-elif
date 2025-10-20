"""Un cine ofrece un descuento del 50% a personas mayores de 60 años. Solicita la 
edad del usuario y determina si aplica para el descuento."""

print("Descuento por edad")

a = int(input("Ingrese una edad (0-150): "))

if a > 150:
    print("Ingrese una edad dentro del rango valido.")
elif a >= 60:
    print("Aplica para el descuento.")
else:
    print("No aplica para el descuento.")