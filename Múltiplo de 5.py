"""Escribe un programa que pida un número y determine si es múltiplo de 5. 
"""

print("Multiplo de 5.")

a = int(input("Ingrese un numero: "))

if a % 5 == 0:
    print(f"El numero {a} es multiplo de 5.")
else:
    print(f"El numero {a} no es multiplo de 5.")
