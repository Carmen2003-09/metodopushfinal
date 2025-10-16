# Método Push
# Inventario inicial
inventario = 10

# Pronóstico de demanda para 5 días
pronostico = [25, 30, 20, 35, 25]

# Demanda real para 5 días
demanda_real = [30, 25, 40, 30, 20]

# Producción planeada (Push) según pronóstico
produccion = pronostico.copy()

print("Día | Pronóstico | Producción | Demanda real | Inventario final")
print("--------------------------------------------------------------")

for dia in range(5):
    # Se produce antes de que llegue la demanda (Push)
    inventario += produccion[dia]

    # Se atiende la demanda real
    if inventario >= demanda_real[dia]:
        inventario -= demanda_real[dia]
    else:
        inventario = 0

    # Mostrar resultados del día
    print(f"{dia+1} | {pronostico[dia]} | {produccion[dia]} | {demanda_real[dia]} | {inventario}")
