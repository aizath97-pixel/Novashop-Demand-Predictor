import pandas as pd
import matplotlib.pyplot as plt

from preparar_datos import preparar_datos


# Cargar los datos y resultados guardados
df, entrenamiento, prueba = preparar_datos()

resultados = pd.read_csv(
    "results/predicciones_enero_2026.csv"
)

evaluacion = pd.read_csv(
    "results/predicciones_periodo_prueba.csv"
)

# Convertir las fechas de evaluación
evaluacion["fecha"] = pd.to_datetime(
    evaluacion["fecha"]
)


# Generar una gráfica para cada producto
for producto in df["producto"].unique():

    # Obtener las ventas utilizadas durante el entrenamiento
    datos_entrenamiento = entrenamiento[
        entrenamiento["producto"] == producto
    ]

    # Obtener los resultados de evaluación
    datos_evaluacion = evaluacion[
        evaluacion["producto"] == producto
    ].copy()

    # Obtener la estimación del siguiente mes
    resultado_futuro = resultados[
        resultados["producto"] == producto
    ]

    fecha_futura = pd.to_datetime("2026-01-01")

    ventas_futuras = resultado_futuro[
        "ventas_estimadas"
    ].iloc[0]

    # Crear la gráfica
    plt.figure(figsize=(10, 5))

    plt.plot(
        datos_entrenamiento["fecha"],
        datos_entrenamiento["unidades_vendidas"],
        marker="o",
        label="Ventas de entrenamiento"
    )

    plt.plot(
        datos_evaluacion["fecha"],
        datos_evaluacion["ventas_reales"],
        marker="o",
        label="Ventas reales de evaluación"
    )

    plt.plot(
        datos_evaluacion["fecha"],
        datos_evaluacion["ventas_predichas"],
        marker="o",
        linestyle="--",
        label="Predicciones del modelo"
    )

    plt.scatter(
        [fecha_futura],
        [ventas_futuras],
        color="red",
        marker="X",
        s=100,
        label="Estimación enero 2026"
    )

    plt.title(f"Predicción de demanda: {producto}")
    plt.xlabel("Mes")
    plt.ylabel("Unidades vendidas")

    plt.xticks(rotation=45)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    # Guardar la gráfica
    nombre_archivo = producto.lower() + ".png"

    plt.savefig(f"results/{nombre_archivo}")

    plt.show()
    plt.close()


print("\nGráficas generadas correctamente.")
