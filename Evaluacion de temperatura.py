"""Solicita la temperatura en grados Celsius e imprime un mensaje dependiendo del 
valor: 
○ Menos de 0°C: “Hace mucho frío” 
○ Entre 0°C y 20°C: “Clima fresco” 
○ Entre 21°C y 30°C: “Clima agradable” 
○ Más de 30°C: “Hace mucho calor” """

print("Evaluacion de temperatura")

a = int(input("Ingrese una temperatura en grados Celcius: "))

if a < 0:
    print("Hace mucho frio.")
elif a >= 0 and a <= 20:
    print("Clima fresco.")
elif a >= 21 and a <= 30:
    print("Clima agradable.")
else:
    print("Hace mucho calor.")