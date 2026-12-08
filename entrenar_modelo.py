import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

from preparar_datos import preparar_datos


df, entrenamiento, prueba = preparar_datos()

resultados = []
predicciones_evaluacion = []

for producto in df["producto"].unique():

    datos_entrenamiento = entrenamiento[
        entrenamiento["producto"] == producto
    ]

    datos_prueba = prueba[
        prueba["producto"] == producto
    ]

    # Separar las variables de entrenamiento
    X_train = datos_entrenamiento[["mes_numero"]]
    y_train = datos_entrenamiento["unidades_vendidas"]

    # Separar las variables de evaluación
    X_test = datos_prueba[["mes_numero"]]
    y_test = datos_prueba["unidades_vendidas"]

    # Primer modelo: entrenamiento con 18 meses
    modelo_evaluacion = LinearRegression()
    modelo_evaluacion.fit(X_train, y_train)

    # Evaluar el modelo con los 6 meses restantes
    predicciones = modelo_evaluacion.predict(X_test)

    error = mean_absolute_error(
        y_test,
        predicciones
    )

    # Guardar las predicciones del periodo de evaluación
    for fecha, real, estimada in zip(
        datos_prueba["fecha"],
        y_test,
        predicciones
    ):
        predicciones_evaluacion.append({
            "producto": producto,
            "fecha": fecha.strftime("%Y-%m"),
            "ventas_reales": real,
            "ventas_predichas": round(estimada, 2)
        })

    # Segundo modelo: entrenamiento con los 24 meses
    X_completo = df[
        df["producto"] == producto
    ][["mes_numero"]]

    y_completo = df[
        df["producto"] == producto
    ]["unidades_vendidas"]

    modelo_final = LinearRegression()
    modelo_final.fit(X_completo, y_completo)

    # Predecir enero de 2026
    siguiente_mes = pd.DataFrame({
        "mes_numero": [df["mes_numero"].max() + 1]
    })

    prediccion_futura = modelo_final.predict(
        siguiente_mes
    )[0]

    ventas_estimadas = max(
        0,
        round(prediccion_futura)
    )

    resultados.append({
        "producto": producto,
        "error_mae": round(error, 2),
        "ventas_estimadas": ventas_estimadas
    })

    print(f"\nProducto: {producto}")
    print(f"Error MAE: {error:.2f}")
    print(
        "Ventas estimadas para enero de 2026: "
        f"{ventas_estimadas} unidades"
    )


# Guardar el resumen de resultados
df_resultados = pd.DataFrame(resultados)

df_resultados.to_csv(
    "results/predicciones_enero_2026.csv",
    index=False
)

# Guardar las predicciones del periodo de evaluación
df_evaluacion = pd.DataFrame(
    predicciones_evaluacion
)

df_evaluacion.to_csv(
    "results/predicciones_periodo_prueba.csv",
    index=False
)

print("\nProceso de entrenamiento finalizado.")
print("\nResumen de resultados:")
print(df_resultados)

print(
    "\nPredicciones del periodo de evaluación guardadas."
)
