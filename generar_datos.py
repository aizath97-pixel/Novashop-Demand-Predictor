import pandas as pd
import numpy as np

# Semilla para obtener los mismos datos en cada ejecución
np.random.seed(42)

# Productos que administraría NovaShop
productos = {
    "Teclado": {"base": 20, "tendencia": 0.5},
    "Raton": {"base": 30, "tendencia": 0.3},
    "Audifonos": {"base": 15, "tendencia": 0.7}
}

# Periodo de simulación: enero de 2024 a diciembre de 2025
fechas = pd.date_range(
    start="2024-01-01",
    end="2025-12-01",
    freq="MS"
)

registros = []

for producto, caracteristicas in productos.items():

    for mes, fecha in enumerate(fechas):

        base = caracteristicas["base"]
        tendencia = caracteristicas["tendencia"]

        # Incremento gradual de la demanda
        crecimiento = tendencia * mes

        # Variación aleatoria para simular cambios en las ventas
        variacion = np.random.normal(0, 3)

        # Cálculo de unidades vendidas
        ventas = max(0, round(base + crecimiento + variacion))

        registros.append({
            "fecha": fecha.strftime("%Y-%m"),
            "producto": producto,
            "unidades_vendidas": ventas
        })

# Convertir los registros en una tabla
df = pd.DataFrame(registros)

# Guardar el conjunto de datos
df.to_csv("data/ventas_historicas.csv", index=False)

print("Conjunto de datos generado correctamente.")
print(df.head(10))
print(f"\nTotal de registros: {len(df)}")
