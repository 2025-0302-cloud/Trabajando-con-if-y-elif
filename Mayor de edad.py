""""Solicita la edad de una persona e imprime si es mayor o menor de edad (mayor de 
18 años). """

print("Mayor de edad.")

a = int(input("Ingrese una edad (0-150): "))

if a > 150:
    print("Ingrese una edad dentro del rango valido.")
elif a >= 18:
    print("Es mayor de edad")
else:
    print("Es menor de edad")

