import pandas as pd


def preparar_datos():
    # Cargar el conjunto de datos
    df = pd.read_csv("data/ventas_historicas.csv")

    # Convertir la columna de fechas
    df["fecha"] = pd.to_datetime(df["fecha"])

    # Crear una variable numérica para representar el tiempo
    primer_anio = df["fecha"].min().year
    primer_mes = df["fecha"].min().month

    df["mes_numero"] = (
        (df["fecha"].dt.year - primer_anio) * 12
        + (df["fecha"].dt.month - primer_mes)
    )

    # Separar los datos para entrenamiento y evaluación
    entrenamiento = df[df["mes_numero"] < 18]
    prueba = df[df["mes_numero"] >= 18]

    return df, entrenamiento, prueba


if __name__ == "__main__":
    df, entrenamiento, prueba = preparar_datos()

    print("Datos preparados correctamente.\n")
    print(df.head(10))

    print("\nRegistros para entrenamiento:", len(entrenamiento))
    print("Registros para evaluación:", len(prueba))

    print("\nProductos disponibles:")
    print(df["producto"].unique())
