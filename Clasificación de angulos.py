"""Solicita al usuario el valor de un ángulo en grados y determina si es agudo (<90°), 
recto (90°), obtuso (>90° y <180°) o llano (180°). """

print("Clasificacion de angulos")

a = int(input("Ingrese un angulo: "))

if a <90:
    print("Angulo agudo.")
elif a == 90:
    print("Angulo recto")
elif a > 90 and a < 180:
    print("Angulo obtuso")
elif a == 180:
    print("Angulo llano")
else:
    print("Angulo llano")

