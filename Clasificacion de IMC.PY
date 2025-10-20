"""Solicita el peso (kg) y la altura (m) de una persona, calcula su Índice de Masa 
Corporal (IMC = peso / altura²) y clasifícalo: 
○ <18.5: Bajo peso 
○ 18.5-24.9: Normal 
○ 25-29.9: Sobrepeso 
○ 30 o más: Obesidad"""

print("Clasificacion de IMC")

a = float(input("Ingrese su peso (kg): "))
b = float(input("Ingrese su altura (m): "))

IMC = a / b**2

if IMC < 18.5:
    print("Bajo peso.")
elif IMC >= 18.5 and IMC <= 24.9:
    print("Normal.")
elif IMC >= 25 and IMC <= 29.9:
    print("Sobrepeso.")
else:
    print("Obesidad.")