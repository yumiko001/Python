"""
Plantilla Inicial - Simulador de Cuentas de Streaming (CON ERRORES LÓGICOS)
Propósito: Calcular consumo de red y tarifas de suscripción familiar.
Paula Canela Pérez
"""

print("--- REPORTE DE INICIO DE SESIÓN DE STREAMING ---")

# --- VARIABLES DE CONFIGURACIÓN ---
PLAN_BASE_NETFLIX = 9.99
PLAN_BASE_DISNEY = 5.99
COSTO_EXTRA_PERFIL_4K = 2.50
DESCUENTO_COMBO = 3.00  # Descuento por contratar ambas plataformas
IMPUESTO_IVA = 0.21  # 21% de IVA aplicable al total final

# --- REGISTRO DE PERFILES ACTIVOS (Bucle de Control) ---
perfiles_registrados = 0
maximo_perfiles = 3

while perfiles_registrados < maximo_perfiles:
    nombre_perfil = input(f"Introduce nombre para perfil #{perfiles_registrados + 1}: ")
    nombre_limpio = nombre_perfil.strip()
    print(f"-> Perfil '{nombre_limpio}' registrado con éxito.")
    perfiles_registrados += 1  # solución, se le añade el contador.
    # NOTA DE DEPURACIÓN: El contador 'perfiles_registrados' no se incrementa

# --- SELECCIÓN DE CALIDAD DE STREAMING ---
print("\n--- CONFIGURACIÓN DE RESOLUCIÓN ---")
perfiles_en_4k = int(input("¿Cuántos perfiles usarán transmisión en 4K?: "))

# --- CÁLCULO DE COSTES ---
# Fórmula deseada: Subtotal = Netflix + Disney - Descuento + (Perfiles 4K * Costo Extra)
subtotal_suscripcion = (
        PLAN_BASE_NETFLIX + PLAN_BASE_DISNEY - DESCUENTO_COMBO + (perfiles_en_4k * COSTO_EXTRA_PERFIL_4K)
)

# ERROR LÓGICO: Operación de IVA errónea

total_con_iva = subtotal_suscripcion * (1.0 + IMPUESTO_IVA)  # SOLUCION, se le agregan los parentesis

print(f"\nSubtotal calculado: {subtotal_suscripcion:.2f}€")
print(f"Total Neto con IVA: {total_con_iva:.2f}€")

# --- ESTIMACIÓN DE ANCHO DE BANDA ---
# Regla de negocio: Perfil HD = 5.0 Mbps | Perfil 4K = 15.0 Mbps.
# Si el consumo total supera 20 Mbps y la red NO es de Fibra, emitir advertencia.

perfiles_hd = maximo_perfiles - perfiles_en_4k
consumo_total_mbps = (perfiles_hd * 5.0) + (perfiles_en_4k * 15.0)

tipo_red = input("\n¿Tipo de conexión ('Fibra' o 'ADSL')?: ").strip().capitalize()
es_fibra = tipo_red == "Fibra"

print(f"\nConsumo estimado de red: {consumo_total_mbps:.1f} Mbps")

# ERROR LÓGICO: Evaluación condicional invertida
if consumo_total_mbps > 20.0 and not es_fibra:
    print("⚠️ ADVERTENCIA: Alto consumo detectado. Riesgo de microcortes.")
else:
    print("✅ Estado de conexión: Red estable para streaming simultáneo.")
