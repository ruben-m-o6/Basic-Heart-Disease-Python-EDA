# Basic-Heart-Disease-Python-EDA

## Visión general

Este proyecto ofrece un flujo completo para trabajar con datos de enfermedades cardiovasculares, desde la limpieza de datos hasta la exposición de un modelo de predicción mediante una API REST.

## Objetivo

- Preparar y limpiar datos originales de pacientes.
- Entrenar un modelo de clasificación basado en regresión logística.
- Publicar un servicio API para predecir riesgo cardiovascular.

## Estructura del repositorio

- `data/raw/cardio_train.csv` — datos originales sin procesar.
- `data/processed/cardio_train_clean.csv` — datos limpios generados por el pipeline.
- `src/cardio_train_data_cleaning.py` — script de limpieza y preprocesamiento.
- `src/modelo_predictivo.py` — definición de la clase `ModeloCardio` y funciones de entrenamiento.
- `src/api.py` — servidor FastAPI que expone el endpoint de predicción.
- `notebooks/` — notebooks para análisis exploratorio y prueba del modelo.
- `modelo_cardio.pkl` — modelo serializado usado por la API.

## Requisitos

- Python 3.8 o superior
- Entorno virtual recomendado

Dependencias principales:
- fastapi
- uvicorn
- pydantic
- pandas
- numpy
- scikit-learn
- joblib
- matplotlib
- seaborn
- jupyter
- jupyterlab
- requests
- python-dotenv
- gunicorn

## Instalación

Desde la raíz del proyecto:

```bash
cd "c:\Users\moren\Desktop\Codigo Biomedico\Basic-Heart-Disease-Python-EDA"
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

> Si ya tienes un entorno virtual activo, puedes omitir la creación del mismo.

## Flujo de trabajo

### 1. Generar datos limpios

Ejecuta el script de limpieza:

```bash
python src\cardio_train_data_cleaning.py
```

Salida esperada:

- `data/processed/cardio_train_clean.csv`

### 2. Entrenar el modelo

El entrenamiento y la evaluación están definidos en `src/modelo_predictivo.py`.

Puedes ejecutar el notebook `notebooks/pruebas_modelo_predictivo.ipynb` para realizar:

- carga de datos procesados
- entrenamiento del modelo
- evaluación de precisión y matriz de confusión

> Nota: si ya dispones de `modelo_cardio.pkl`, la API lo cargará directamente.

### 3. Ejecutar la API

Para iniciar el servidor FastAPI:

```bash
python src\api.py
```

Abre luego en el navegador:

- `http://127.0.0.1:8000`
- `http://127.0.0.1:8000/docs`

### 4. Ejecutar con uvicorn

Si prefieres arrancar el servidor con `uvicorn`:

```bash
python -m uvicorn src.api:app --reload --host 127.0.0.1 --port 8000
```

## Endpoints disponibles

### GET /

Retorna un mensaje de bienvenida y el estado del servicio.

### POST /predecir

Recibe los datos de un paciente y devuelve la predicción.

Ejemplo de payload:

```json
{
  "edad": 45,
  "imc": 27.5,
  "sistolica": 130,
  "diastolica": 85,
  "colesterol": 2,
  "glucosa": 1
}
```

Respuesta de ejemplo:

```json
{
  "resultado": "paciente sano",
  "fiabilidad": "72%"
}
```

## Consideraciones

- Ejecuta siempre los scripts desde la raíz del repositorio.
- Asegúrate de que `modelo_cardio.pkl` exista antes de arrancar `src/api.py`.
- Si `uvicorn` no está disponible, ejecuta `python -m pip install uvicorn`.

## Recomendaciones

- Mantén un entorno virtual limpio y específico para este proyecto.
- Valida el archivo `data/processed/cardio_train_clean.csv` tras ejecutar la limpieza.
- Accede a `/docs` para probar la API de forma interactiva.

## Créditos
Proyecto desarrollado para el canal de YouTube [@CódigoBiomedicoES](https://www.youtube.com/@CodigoBiomedicoES)
