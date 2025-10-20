"""Escribe un programa que solicite un número del 1 al 7 y muestre el día de la 
semana correspondiente (1 es lunes, 7 es domingo). """

print("Dia de la semana")

a = int(input("Ingrese un numero dentro del rango (1-7): "))

if a > 7 or a < 1:
    print("Ingrese un numero dentro del rango valido.")
elif a == 1:
    print("Lunes")
elif a == 2:
    print("Martes")
elif a == 3:
    print("Miercoles")
elif a == 4:
    print("Jueves")
elif a == 5:
    print("Viernes")
elif a == 6:
    print("Sabado")
else:
    print("Domingo")

