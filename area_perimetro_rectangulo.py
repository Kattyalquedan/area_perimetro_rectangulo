"""
Programa: Cálculo de área y perímetro de un rectángulo
Descripción: Este programa solicita las dimensiones de un rectángulo,
calcula su área y su perímetro, y evalúa si el área es mayor a un valor dado.
"""

# Solicitar datos al usuario
nombre_usuario = input("Ingrese su nombre: ")

# Base y altura del rectángulo (float)
base_rectangulo = float(input("Ingrese la base del rectángulo: "))
altura_rectangulo = float(input("Ingrese la altura del rectángulo: "))

# Cálculo del área y perímetro
area_rectangulo = base_rectangulo * altura_rectangulo
perimetro_rectangulo = 2 * (base_rectangulo + altura_rectangulo)

# Evaluación lógica (boolean)
area_grande = area_rectangulo > 50

# Mostrar resultados
print("\n--- Resultados ---")
print(f"Usuario: {nombre_usuario}")
print(f"Área del rectángulo: {area_rectangulo}")
print(f"Perímetro del rectángulo: {perimetro_rectangulo}")

# Condición
if area_grande:
    print("El rectángulo tiene un área grande")
else:
    print("El rectángulo tiene un área pequeña")
