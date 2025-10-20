"""Solicita la calificación de un estudiante (0-100) y determina si aprobó (mínimo 60) o 
reprobó. """

print("Calificacion aprobatoria")

a = int(input("Ingrese una calificacion (0-100): "))

if a > 100:
    print("Ingrese una calificacion dentro del rango valido.")
elif a >= 60:
    print("Aprobado")
else:
    print("Reprobado")