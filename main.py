MAX_VIDA = 100
nombre_jugador = "Guerrera k-pop"
vida_actual = 80.5

dano_recibido = 15.0
vida_actual -= dano_recibido  # Equivalente a: vida_actual = vida_actual - dano_recibido

# Verificación del estado mediante casting
porcentaje_vida = (vida_actual / MAX_VIDA) * 100
esta_vivo = vida_actual > 0

print(f"Jugador: {nombre_jugador}")
print(f"Vida restante: {vida_actual}/{MAX_VIDA} ({int(porcentaje_vida)}%)")
print(f"¿Sigue con vida?: {esta_vivo}")

print("------------------------------")
# Formato del código recibido: "PROD-8542-49.99" (Categoría-ID-Precio)
codigo_producto = "PROD-8542-49.99"

# 1. Extraer secciones usando Slicing
categoria = codigo_producto[0:4]
id_producto = codigo_producto[5:9]
precio_str = codigo_producto[10:]

# 2. Convertir el precio a float para calcular el IVA (21%)
precio_base = float(precio_str)
precio_final = precio_base * 1.21

# 3. Mostrar el reporte en consola
print(f"Categoría: {categoria}")
print(f"ID Producto: {id_producto}")
print(f"Precio base: {precio_base}€")
print(f"Precio con IVA (21%): {round(precio_final, 2)}€")

print("------------------------------")
