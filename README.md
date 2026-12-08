# NovaShop Demand Predictor

## 1. Descripción del proyecto

NovaShop Demand Predictor es una prueba de concepto (PoC) que utiliza aprendizaje automático para estimar la demanda futura de productos a partir de registros históricos de ventas.

Su propósito es explorar cómo los modelos de regresión pueden apoyar la planificación del inventario, proporcionando estimaciones de las unidades que podrían venderse durante un periodo determinado.

Este componente se desarrolla de manera independiente y experimental. No está integrado actualmente con NovaShop.

## 2. Objetivo

Desarrollar un modelo de aprendizaje automático capaz de analizar datos históricos de ventas, identificar una tendencia y generar estimaciones de demanda para un periodo futuro.

## 3. Tecnologías utilizadas

- **Python:** lenguaje de programación utilizado para desarrollar la PoC.
- **Pandas:** manipulación y preparación de los datos.
- **NumPy:** generación de datos numéricos y variaciones aleatorias.
- **Scikit-learn:** entrenamiento del modelo de regresión lineal y evaluación de sus resultados.
- **Matplotlib:** generación de gráficas para visualizar los resultados.

## 4. Datos utilizados

El proyecto utiliza un conjunto de datos sintético generado mediante Python.

Características del conjunto de datos:

- 3 productos: Teclado, Ratón y Audífonos.
- 72 registros de ventas.
- Periodo comprendido entre enero de 2024 y diciembre de 2025.
- Datos expresados en unidades vendidas por mes.

Los registros son ficticios y se utilizan exclusivamente con fines de experimentación.

## 5. Estructura del proyecto

```text
NovaShop-Demand-Predictor/
│
├── data/
│   └── ventas_historicas.csv
│
├── results/
│   ├── predicciones_enero_2026.csv
│   ├── predicciones_periodo_prueba.csv
│   ├── audifonos.png
│   ├── raton.png
│   └── teclado.png
│
├── generar_datos.py
├── preparar_datos.py
├── entrenar_modelo.py
├── visualizar_resultados.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 6. Instalación y configuración

Se requiere tener Python instalado.

1. Clonar o descargar el repositorio.
2. Abrir una terminal en la carpeta del proyecto.
3. Crear un entorno virtual:

```bash
python -m venv venv
```

4. Activar el entorno virtual en Windows:

```bash
venv\Scripts\activate
```

5. Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

## 7. Ejecución

Los siguientes comandos deben ejecutarse desde la carpeta raíz del proyecto y en el orden indicado.

**1. Generar los datos históricos**

```bash
python generar_datos.py
```

Este script crea el conjunto de datos sintético y lo guarda en `data/ventas_historicas.csv`.

**2. Preparar los datos**

```bash
python preparar_datos.py
```

Este proceso convierte las fechas, genera una variable numérica para representar el tiempo y divide los registros en datos de entrenamiento y evaluación.

**3. Entrenar y evaluar el modelo**

```bash
python entrenar_modelo.py
```

Se entrena un modelo de regresión lineal para cada producto. Posteriormente, se evalúa mediante el error absoluto medio (MAE) y se generan estimaciones para enero de 2026.

**4. Visualizar los resultados**

```bash
python visualizar_resultados.py
```

Este script genera una gráfica individual para cada producto y guarda las imágenes en la carpeta `results/`.

## 8. Resultados experimentales

La ejecución actual produjo las siguientes estimaciones:

| Producto  | Error MAE | Estimación enero de 2026 |
| --------- | --------: | -----------------------: |
| Audífonos |      1.70 |              33 unidades |
| Ratón     |      1.72 |              37 unidades |
| Teclado   |      2.72 |              28 unidades |

El MAE representa el promedio de las diferencias absolutas entre las ventas reales y las predicciones del modelo durante el periodo de evaluación.

Estos resultados corresponden exclusivamente al conjunto de datos sintético utilizado en la prueba de concepto. No representan pronósticos comerciales reales.

## 9. Alcance y limitaciones

Esta prueba de concepto permite experimentar con el entrenamiento de un modelo de regresión lineal y observar su capacidad para estimar ventas futuras.

Entre sus limitaciones se encuentran:

- Utiliza datos simulados y no registros comerciales reales.
- Trabaja únicamente con tres productos.
- Considera principalmente la evolución temporal de las ventas.
- No contempla factores externos como temporadas, promociones, cambios de precios o comportamiento del mercado.
- No está conectada con la base de datos ni con los módulos de NovaShop.

## 10. Posible integración futura con NovaShop

Una vez que NovaShop disponga de un módulo funcional de ventas y un historial de transacciones, podría evaluarse la integración de este componente.

La aplicación podría proporcionar registros históricos mediante una API o una consulta segura a la base de datos. Posteriormente, un servicio predictivo podría procesar esa información y devolver estimaciones de demanda para apoyar las decisiones de abastecimiento.

Esta integración se plantea como una posibilidad futura y no forma parte del alcance actual de la PoC.

## 11. Consideraciones finales

NovaShop Demand Predictor demuestra, a pequeña escala, cómo el aprendizaje automático puede aplicarse al análisis de ventas y a la estimación de demanda.

Su desarrollo constituye una aproximación experimental a la incorporación de tecnologías emergentes en soluciones de gestión comercial.
