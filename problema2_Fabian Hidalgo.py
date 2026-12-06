# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 2: Promoción en el menú de un restaurante
# estudiante: fabian samuel hidalgo quintero

# Función que calcula el precio final de un producto
def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral_precio):
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
    return precio_final

# 1. Matriz con 6 productos de diferentes categorías: [Nombre, Categoría, Precio base]
menu_restaurante = [
    ["Churrasco Argentino", "Carnes", 45000],
    ["Limonada de Coco", "Bebidas", 12000],
    ["Salmón a la Plancha", "Pescados", 48000],
    ["Lasaña Boloñesa", "Pastas", 32000],
    ["Tiramisú Italiano", "Postres", 16000],
    ["Empanadas Criollas", "Entradas", 14000]
]

# 2. Definir la categoría objetivo y el umbral de precio
categoria_objetivo = "Carnes"
umbral_precio = 30000

print("--- REPORTE DE PROMOCIONES DEL MENÚ ---")
print("Categoría en promoción:", categoria_objetivo)
print("Aplica para precios mayores a:", umbral_precio)
print("---------------------------------------")

# 3. Ciclo para recorrer cada fila de la matriz
for producto in menu_restaurante:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    # Llamamos a la función para obtener el precio final
    precio_final = calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral_precio)
    
    # Mostramos los resultados solicitados
    print("Producto:", nombre, "| Precio base:", precio_base, "| Precio final:", precio_final)