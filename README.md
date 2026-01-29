
# Basic-Heart-Disease-Python-EDA

Este proyecto contiene todo lo necesario para realizar un Análisis Exploratorio de Datos (EDA) y un modelo predictivo básico sobre enfermedades cardiovasculares usando Python.

## Estructura del proyecto

- **data/raw/**: Datos originales sin procesar (`cardio_train.csv`).
- **data/processed/**: Datos limpios y procesados listos para análisis/modelado (`cardio_train_clean.csv`).
- **src/**: Scripts principales del proyecto:
  - `cardio_train_data_cleaning.py`: Limpieza y preprocesamiento de los datos.
  - `modelo_predictivo.py`: Implementación de un modelo de regresión logística para predecir enfermedad cardiovascular.
- **notebooks/**: Jupyter Notebooks para análisis y pruebas:
  - `analisis_dataset_cardiovascular.ipynb`: EDA y visualización de los datos.
  - `pruebas_modelo_predictivo.ipynb`: Entrenamiento y evaluación del modelo predictivo.

## Descripción de los scripts

### Limpieza de datos
El script `src/cardio_train_data_cleaning.py` realiza:
- Eliminación de duplicados
- Conversión de edad a años
- Filtrado de valores extremos y errores
- Limpieza de variables categóricas
- Exportación del dataset limpio a `data/processed/cardio_train_clean.csv`

### Modelo predictivo
El script `src/modelo_predictivo.py` implementa la clase `ModeloCardio` que:
- Entrena un modelo de regresión logística usando variables seleccionadas
- Evalúa el modelo y muestra la matriz de confusión

## Uso rápido

1. **Limpieza de datos:**
	Ejecuta el script de limpieza para generar el archivo limpio:
	```bash
	python src/cardio_train_data_cleaning.py
	```
2. **Análisis exploratorio:**
	Abre y ejecuta el notebook `notebooks/analisis_dataset_cardiovascular.ipynb` para visualizar y analizar los datos.
3. **Entrenamiento del modelo:**
	Puedes probar el modelo predictivo desde el notebook `notebooks/pruebas_modelo_predictivo.ipynb` o usando la clase `ModeloCardio` directamente.

## Requisitos

- Python 3.8+
- pandas, numpy, matplotlib, seaborn, scikit-learn, jupyter

Instala las dependencias con:
```bash
pip install -r requirements.txt
```

## Créditos
Proyecto realizado para el canal de YouTube [@CódigoBiomedicoES](https://www.youtube.com/@CodigoBiomedicoES)
