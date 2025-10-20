"""Pide la hora (0-23) y determina si es "Mañana" (6-11), "Tarde" (12-17), "Noche" 
(18-23) o "Madrugada" (0-5). """

print("Conversion de horas a turnos")

a = int(input("Ingrese una hora (0-23): "))

if a < 0 or a > 23:
    print("Error, ingrese una hora dentro del rango valido.")
elif a >= 6 and a <= 11:
    print("Es de mañana.")
elif a >= 12 and a <= 17:
    print("Es de tarde.")
elif a >= 18 and a <= 23:
    print("Es de noche.")
else:
    print("Es de madrugada.")
