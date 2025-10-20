"""Solicita el precio de un producto y aplica descuentos según el monto: 
○ Menos de $50: sin descuento 
○ Entre $50 y $100: 5% 
○ Más de $100: 10% """

print("Calculadora de descuentos")

producto = float(input("Ingrese el precio del producto: "))
descuento = 0
excedente_100 = (100 - 50) * 0.1

if producto <= 50:
    print("Sin descuento")
elif producto <= 100:
    descuento = (producto - 50) * 0.05
    print(f"El producto cuesta {producto} y tu descuento es {descuento}")
else:
    descuento = (producto - 100) * 0.10 + excedente_100
    print(f"TEl producto cuesta {producto} y tu descuento es {descuento}")

