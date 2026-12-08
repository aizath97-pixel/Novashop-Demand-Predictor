import pandas as pd
from pathlib import Path


def preparar_datos():

    # Verificar que el archivo exista
    ruta_archivo = Path("data/ventas_historicas.csv")

    if not ruta_archivo.exists():
        raise FileNotFoundError(
            "No se encontró el archivo de ventas históricas."
        )

    # Cargar el conjunto de datos
    df = pd.read_csv(ruta_archivo)

    # Verificar que existan las columnas necesarias
    columnas_requeridas = [
        "fecha",
        "producto",
        "unidades_vendidas"
    ]

    for columna in columnas_requeridas:
        if columna not in df.columns:
            raise ValueError(
                f"Falta la columna requerida: {columna}"
            )

    # Verificar que el conjunto de datos no esté vacío
    if df.empty:
        raise ValueError(
            "El conjunto de datos no contiene registros."
        )

    # Verificar que no existan valores vacíos
    if df[columnas_requeridas].isnull().any().any():
        raise ValueError(
            "El conjunto de datos contiene valores vacíos."
        )

    # Convertir y validar las fechas
    df["fecha"] = pd.to_datetime(
        df["fecha"],
        errors="coerce"
    )

    if df["fecha"].isnull().any():
        raise ValueError(
            "Se encontraron fechas con formato inválido."
        )

    # Validar las unidades vendidas
    df["unidades_vendidas"] = pd.to_numeric(
        df["unidades_vendidas"],
        errors="coerce"
    )

    if df["unidades_vendidas"].isnull().any():
        raise ValueError(
            "Las unidades vendidas deben ser valores numéricos."
        )

    if (df["unidades_vendidas"] < 0).any():
        raise ValueError(
            "Las unidades vendidas no pueden ser negativas."
        )

    if (df["unidades_vendidas"] % 1 != 0).any():
        raise ValueError(
            "Las unidades vendidas deben ser números enteros."
        )

    # Verificar que existan productos identificados
    if (df["producto"].astype(str).str.strip() == "").any():
        raise ValueError(
            "Se encontraron productos sin identificación."
        )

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

    # Verificar que existan datos para ambos procesos
    if entrenamiento.empty or prueba.empty:
        raise ValueError(
            "No hay suficientes registros para entrenar "
            "y evaluar el modelo."
        )

    return df, entrenamiento, prueba


if __name__ == "__main__":

    df, entrenamiento, prueba = preparar_datos()

    print("Datos preparados y validados correctamente.\n")

    print(df.head(10))

    print("\nRegistros para entrenamiento:", len(entrenamiento))
    print("Registros para evaluación:", len(prueba))

    print("\nProductos disponibles:")
    print(df["producto"].unique())
