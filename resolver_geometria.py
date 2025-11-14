"""
Resolución de ejercicios de geometría - Áreas y Perímetros
"""

import math

print("=" * 60)
print("RESOLUCIÓN DE EJERCICIOS DE GEOMETRÍA")
print("=" * 60)

# 1) CUADRADO de 8 cm cada lado (color verde)
print("\n1) CUADRADO (color verde)")
print("-" * 40)
lado_cuadrado = 8  # cm
area_cuadrado = lado_cuadrado ** 2
perimetro_cuadrado = 4 * lado_cuadrado
print(f"Lado: {lado_cuadrado} cm")
print(f"Área = lado² = {lado_cuadrado}² = {area_cuadrado} cm²")
print(f"Perímetro = 4 × lado = 4 × {lado_cuadrado} = {perimetro_cuadrado} cm")

# 2) TRIÁNGULO de 5 cm en Base y 6 cm su Altura (color azul)
print("\n2) TRIÁNGULO (color azul)")
print("-" * 40)
base_triangulo = 5  # cm
altura_triangulo = 6  # cm
area_triangulo = (base_triangulo * altura_triangulo) / 2
# Para el perímetro necesitamos calcular los lados
# Asumiendo triángulo isósceles con base 5 y altura 6
# Los lados iguales se calculan con Pitágoras: √((base/2)² + altura²)
lado_triangulo = math.sqrt((base_triangulo/2)**2 + altura_triangulo**2)
perimetro_triangulo = base_triangulo + 2 * lado_triangulo
print(f"Base: {base_triangulo} cm")
print(f"Altura: {altura_triangulo} cm")
print(f"Área = (base × altura) / 2 = ({base_triangulo} × {altura_triangulo}) / 2 = {area_triangulo} cm²")
print(f"Lados iguales: {lado_triangulo:.2f} cm (calculado con Pitágoras)")
print(f"Perímetro = {base_triangulo} + 2 × {lado_triangulo:.2f} = {perimetro_triangulo:.2f} cm")

# 3) RECTÁNGULO de 9 cm de Ancho y 5 cm de Alto (color rosa)
print("\n3) RECTÁNGULO (color rosa)")
print("-" * 40)
ancho_rectangulo = 9  # cm
alto_rectangulo = 5  # cm
area_rectangulo = ancho_rectangulo * alto_rectangulo
perimetro_rectangulo = 2 * (ancho_rectangulo + alto_rectangulo)
print(f"Ancho: {ancho_rectangulo} cm")
print(f"Alto: {alto_rectangulo} cm")
print(f"Área = ancho × alto = {ancho_rectangulo} × {alto_rectangulo} = {area_rectangulo} cm²")
print(f"Perímetro = 2 × (ancho + alto) = 2 × ({ancho_rectangulo} + {alto_rectangulo}) = {perimetro_rectangulo} cm")

# 4) TRAPECIO de 7 cm de Base mayor, 5 cm de base menor y 8 cm de Altura (color rojo)
print("\n4) TRAPECIO (color rojo)")
print("-" * 40)
base_mayor_trapecio = 7  # cm
base_menor_trapecio = 5  # cm
altura_trapecio = 8  # cm
area_trapecio = ((base_mayor_trapecio + base_menor_trapecio) * altura_trapecio) / 2
# Para el perímetro necesitamos los lados oblicuos
# Diferencia de bases: (7-5)/2 = 1 cm a cada lado
diferencia = (base_mayor_trapecio - base_menor_trapecio) / 2
lado_oblicuo = math.sqrt(diferencia**2 + altura_trapecio**2)
perimetro_trapecio = base_mayor_trapecio + base_menor_trapecio + 2 * lado_oblicuo
print(f"Base mayor: {base_mayor_trapecio} cm")
print(f"Base menor: {base_menor_trapecio} cm")
print(f"Altura: {altura_trapecio} cm")
print(f"Área = ((Base mayor + base menor) × altura) / 2")
print(f"     = (({base_mayor_trapecio} + {base_menor_trapecio}) × {altura_trapecio}) / 2 = {area_trapecio} cm²")
print(f"Lados oblicuos: {lado_oblicuo:.2f} cm (calculado con Pitágoras)")
print(f"Perímetro = {base_mayor_trapecio} + {base_menor_trapecio} + 2 × {lado_oblicuo:.2f} = {perimetro_trapecio:.2f} cm")

# 5) ROMBO de 7 cm de diagonal mayor y 5 cm de diagonal menor (color café)
print("\n5) ROMBO (color café)")
print("-" * 40)
diagonal_mayor_rombo = 7  # cm
diagonal_menor_rombo = 5  # cm
area_rombo = (diagonal_mayor_rombo * diagonal_menor_rombo) / 2
# Para el perímetro, calculamos el lado usando las mitades de las diagonales
lado_rombo = math.sqrt((diagonal_mayor_rombo/2)**2 + (diagonal_menor_rombo/2)**2)
perimetro_rombo = 4 * lado_rombo
print(f"Diagonal mayor: {diagonal_mayor_rombo} cm")
print(f"Diagonal menor: {diagonal_menor_rombo} cm")
print(f"Área = (diagonal mayor × diagonal menor) / 2")
print(f"     = ({diagonal_mayor_rombo} × {diagonal_menor_rombo}) / 2 = {area_rombo} cm²")
print(f"Lado: {lado_rombo:.2f} cm (calculado con Pitágoras)")
print(f"Perímetro = 4 × lado = 4 × {lado_rombo:.2f} = {perimetro_rombo:.2f} cm")

# 6) ROMBOIDE de 8 cm de Base, 4 cm de Lado y 3.5 cm de altura (color azul/morado)
print("\n6) ROMBOIDE (color azul/morado)")
print("-" * 40)
base_romboide = 8  # cm
lado_romboide = 4  # cm
altura_romboide = 3.5  # cm
area_romboide = base_romboide * altura_romboide
perimetro_romboide = 2 * (base_romboide + lado_romboide)
print(f"Base: {base_romboide} cm")
print(f"Lado: {lado_romboide} cm")
print(f"Altura: {altura_romboide} cm")
print(f"Área = base × altura = {base_romboide} × {altura_romboide} = {area_romboide} cm²")
print(f"Perímetro = 2 × (base + lado) = 2 × ({base_romboide} + {lado_romboide}) = {perimetro_romboide} cm")

# RESUMEN
print("\n" + "=" * 60)
print("RESUMEN DE RESULTADOS")
print("=" * 60)
print(f"\n1) CUADRADO (verde):        Área = {area_cuadrado} cm²,  Perímetro = {perimetro_cuadrado} cm")
print(f"2) TRIÁNGULO (azul):        Área = {area_triangulo} cm²,  Perímetro = {perimetro_triangulo:.2f} cm")
print(f"3) RECTÁNGULO (rosa):       Área = {area_rectangulo} cm²,  Perímetro = {perimetro_rectangulo} cm")
print(f"4) TRAPECIO (rojo):         Área = {area_trapecio} cm²,  Perímetro = {perimetro_trapecio:.2f} cm")
print(f"5) ROMBO (café):            Área = {area_rombo:.1f} cm²,  Perímetro = {perimetro_rombo:.2f} cm")
print(f"6) ROMBOIDE (azul/morado):  Área = {area_romboide} cm²,  Perímetro = {perimetro_romboide} cm")
print("\n" + "=" * 60)
