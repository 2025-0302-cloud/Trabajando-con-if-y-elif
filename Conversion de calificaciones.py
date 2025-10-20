"""Solicita la calificación numérica de un estudiante (0-100) y conviértela en una letra: 
○ 90-100: A 
○ 80-89: B 
○ 70-79: C 
○ 60-69: D 
○ 0-59: F """

print("Conversion de calificaciones")

a = int(input("Ingrese una calificacion (0-100): "))

if a < 0 or a > 100:
    print("Error, ingrese una calificacion dentro del rango.")
elif a >= 90 and a <= 100:
    print(f"{a}: A")
elif a >= 80 and a <= 89:
    print(f"{a}: B")
elif a >= 70 and a <= 79:
    print(f"{a}: C")
elif a >= 60 and a <= 69:
    print(f"{a}: D")
else:
    print(f"{a}: F")