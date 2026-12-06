
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Estudiante: Lizeth Yomarly Saenz Herran
# Grupo: 213022b_2204
# Problema 2 - Promociones de un restaurante

# Constantes de la promoción
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PRECIO = 20000
DESCUENTO = 0.15

# Matriz de productos
menu = [
    ["Hamburguesa", "Platos fuertes", 25000],
    ["Pizza", "Platos fuertes", 30000],
    ["Pasta", "Platos fuertes", 18000],
    ["Pollo a la plancha", "Platos fuertes", 20000],
    ["Ensalada", "Entradas", 12000],
    ["Jugo natural", "Bebidas", 7000],
    ["Brownie", "Postres", 9000],
    ["Torta especial", "Postres", 25000]
]

# Función para calcular el precio final
def calcular_precio_final(categoria, precio_base):

    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        precio_final = precio_base - (precio_base * DESCUENTO)
    else:
        precio_final = precio_base

    return precio_final

# Encabezado del programa
print("=" * 65)
print("       SISTEMA DE PROMOCIONES DEL RESTAURANTE")
print("=" * 65)

print("Categoría en promoción:", CATEGORIA_OBJETIVO)
print("Precio superior a: $", UMBRAL_PRECIO)
print("Descuento: 15%")
print("-" * 65)

print(f"{'Producto':<25}{'Precio base':>20}{'Precio final':>20}")
print("-" * 65)

# Recorrido de la matriz
for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print(f"{nombre:<25}{precio_base:>20,.0f}{precio_final:>20,.0f}")

print("=" * 65)
print("Proceso finalizado correctamente.")
