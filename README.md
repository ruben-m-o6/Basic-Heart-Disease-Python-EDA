# Heart Disease Exploratory Data Analysis (EDA) + API REST

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square)
![FastAPI](https://img.shields.io/badge/FastAPI-0.95+-green?style=flat-square)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

## 📋 Descripción

Este repositorio contiene un análisis exploratorio de datos completo sobre enfermedades cardíacas utilizando Python, junto con una **API REST en FastAPI** para predicción de riesgo cardiovascular en tiempo real.

El proyecto proporciona:
- 📊 Análisis exploratorio completo de datos cardíacos
- 🤖 Modelo de Machine Learning entrenado
- 🔌 API REST para hacer predicciones
- 📚 Documentación interactiva con Swagger UI

Todos los procedimientos se encuentran documentados en el canal de YouTube **@CódigoBiomedicoES**, donde podrás ver la ejecución detallada de cada análisis.

## 🎯 Objetivos del Proyecto

- Realizar un análisis exploratorio completo de datos sobre enfermedades cardíacas
- Identificar patrones y correlaciones en los datos
- Entrenar un modelo de Machine Learning para predicción de riesgo cardíaco
- Exponer el modelo a través de una API REST profesional
- Crear visualizaciones significativas e interpretables
- Proporcionar una base sólida para aplicaciones de salud digital

## 📁 Estructura del Repositorio

```
Basic-Heart-Disease-Python-EDA/
├── README.md                          # Este archivo
├── LICENSE                            # Licencia MIT
├── requirements.txt                   # Dependencias del proyecto
├── modelo_cardio.pkl                  # Modelo ML entrenado (pickle)
├── notebooks/                         # Jupyter Notebooks del análisis
│   ├── 01_exploratory_analysis.ipynb  # Análisis exploratorio
│   ├── 02_data_cleaning.ipynb         # Limpieza de datos
│   └── 03_model_training.ipynb        # Entrenamiento del modelo
├── src/                               # Código fuente
│   └── api.py                         # API REST con FastAPI
└── data/                              # Datos (si aplica)
    └── heart_disease.csv              # Dataset principal
```

## 🚀 Primeros Pasos

### Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Jupyter Notebook o JupyterLab (para notebooks)

### Instalación

1. **Clonar el repositorio:**
```bash
git clone https://github.com/ruben-m-o6/Basic-Heart-Disease-Python-EDA.git
cd Basic-Heart-Disease-Python-EDA
```

2. **Crear un entorno virtual (recomendado):**
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. **Instalar las dependencias:**
```bash
pip install -r requirements.txt
```

## 📊 Sección 1: Análisis Exploratorio de Datos

### Ejecutar los Notebooks

```bash
jupyter notebook
```

Luego abre los notebooks en el navegador y ejecuta las celdas en orden:

#### 1. Análisis Exploratorio
- Carga y descripción general del dataset
- Estadísticas descriptivas
- Análisis de variables numéricas y categóricas
- Detección de valores faltantes
- Matriz de correlación

#### 2. Limpieza de Datos
- Tratamiento de valores atípicos (outliers)
- Imputación de valores faltantes
- Normalización y estandarización de variables
- Transformación de variables categóricas

#### 3. Entrenamiento del Modelo
- División train/test
- Selección de características
- Entrenamiento del modelo
- Evaluación del rendimiento
- Serialización del modelo

## 🔌 Sección 2: API REST para Predicciones

### Ejecutar la API

```bash
uvicorn src.api:app --reload
```

La API estará disponible en `http://localhost:8000`

### Interfaz Interactiva

Accede a la documentación interactiva:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Endpoints Disponibles

#### 1. **GET** `/`
Endpoint de bienvenida con información del sistema.

**Respuesta:**
```json
{
  "mensaje": "Bienvenido a la API de Código Biomédico",
  "sistema": "Detección de Riesgo Cardiovascular",
  "instrucciones": "Visita /docs para probar el modelo interactuando con Swagger UI",
  "estado_modelo": "Cargado correctamente"
}
```

#### 2. **POST** `/predecir`
Realiza una predicción de riesgo cardíaco basada en datos del paciente.

**Parámetros de entrada (JSON):**
```json
{
  "edad": 55,
  "imc": 25.5,
  "sistolica": 120,
  "diastolica": 80,
  "colesterol": 200,
  "glucosa": 100
}
```

**Parámetros:**
| Parámetro | Tipo | Descripción | Ejemplo |
|-----------|------|-------------|---------|
| `edad` | int | Edad del paciente en años | 55 |
| `imc` | float | Índice de Masa Corporal | 25.5 |
| `sistolica` | int | Presión arterial sistólica (mmHg) | 120 |
| `diastolica` | int | Presión arterial diastólica (mmHg) | 80 |
| `colesterol` | int | Nivel de colesterol (mg/dL) | 200 |
| `glucosa` | int | Nivel de glucosa en sangre (mg/dL) | 100 |

**Respuesta exitosa:**
```json
{
  "resultado": "paciente sano",
  "fiabilidad": "72%"
}
```

### Ejemplo de Uso con cURL

```bash
curl -X POST "http://localhost:8000/predecir" \
  -H "Content-Type: application/json" \
  -d '{
    "edad": 55,
    "imc": 25.5,
    "sistolica": 120,
    "diastolica": 80,
    "colesterol": 200,
    "glucosa": 100
  }'
```

### Ejemplo de Uso con Python

```python
import requests

url = "http://localhost:8000/predecir"
datos = {
    "edad": 55,
    "imc": 25.5,
    "sistolica": 120,
    "diastolica": 80,
    "colesterol": 200,
    "glucosa": 100
}

response = requests.post(url, json=datos)
print(response.json())
```

### Ejemplo de Uso con JavaScript

```javascript
const datos = {
    edad: 55,
    imc: 25.5,
    sistolica: 120,
    diastolica: 80,
    colesterol: 200,
    glucosa: 100
};

fetch('http://localhost:8000/predecir', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json'
    },
    body: JSON.stringify(datos)
})
.then(response => response.json())
.then(data => console.log(data));
```

## 📚 Herramientas y Librerías Utilizadas

### Para EDA
- **pandas**: Manipulación y análisis de datos
- **NumPy**: Computación numérica
- **Matplotlib**: Visualización de datos
- **Seaborn**: Visualización estadística
- **Scikit-learn**: Herramientas de machine learning y preprocesamiento

### Para API
- **FastAPI**: Framework web moderno y rápido
- **Uvicorn**: Servidor ASGI
- **Pydantic**: Validación de datos
- **Joblib**: Serialización de modelos

## 📖 Recursos Adicionales

- **Canal de YouTube**: [@CódigoBiomedicoES](https://www.youtube.com/c/CódigoBiomedicoES)
- **Documentación FastAPI**: [fastapi.tiangolo.com](https://fastapi.tiangolo.com)
- **Documentación Scikit-learn**: [scikit-learn.org](https://scikit-learn.org)
- **Documentación Pandas**: [pandas.pydata.org](https://pandas.pydata.org)

## 💡 Casos de Uso

Este proyecto es ideal para:
- Estudiantes que desean aprender análisis exploratorio de datos
- Desarrolladores que aprenden a crear APIs con FastAPI
- Profesionales de datos que buscan referencia de mejores prácticas
- Profesionales de la salud interesados en análisis de datos biomédicos
- Desarrolladores en ciencia de datos que exploran nuevos datasets
- Startups de salud digital que necesitan una base para predicción de riesgo

## 🔍 Conjunto de Datos

El análisis utiliza un dataset de enfermedades cardíacas que contiene variables clínicas y demográficas. Las variables incluyen:
- **Demográficas**: Edad, sexo
- **Cardiovasculares**: Presión arterial sistólica y diastólica, colesterol, glucosa
- **Antropométricas**: IMC (Índice de Masa Corporal)
- **Variable objetivo**: Presencia o ausencia de enfermedad cardíaca

## 📝 Notas Importantes

- Asegúrate de seguir los notebooks en orden secuencial
- El modelo se carga automáticamente al iniciar la API
- El archivo `modelo_cardio.pkl` debe estar en el directorio raíz
- Algunos análisis pueden requerir ajustes según tu versión específica de Python
- Consulta la documentación de las librerías si encuentras errores de compatibilidad

## ⚙️ Configuración Avanzada

### Variables de Entorno (Opcional)

Puedes crear un archivo `.env` para configurar:
```
API_PORT=8000
MODEL_PATH=modelo_cardio.pkl
DEBUG=True
```

### Deployment

Para deployar la API en producción:

```bash
# Con Gunicorn + Uvicorn
gunicorn src.api:app --workers 4 --worker-class uvicorn.workers.UvicornWorker

# Con Docker
docker build -t heart-disease-api .
docker run -p 8000:8000 heart-disease-api
```

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Si tienes sugerencias de mejora o encuentras errores:

1. Haz un fork del repositorio
2. Crea una rama para tu feature (`git checkout -b feature/mi-mejora`)
3. Commit tus cambios (`git commit -am 'Agrego mi mejora'`)
4. Push a la rama (`git push origin feature/mi-mejora`)
5. Abre un Pull Request

## 🐛 Reportar Problemas

Si encuentras un bug o tienes una sugerencia:
1. Abre un issue describiendo el problema
2. Incluye pasos para reproducir el error
3. Adjunta logs o capturas de pantalla si es relevante

## 📄 Licencia

Este proyecto está bajo la licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 📧 Contacto

Para preguntas o sugerencias relacionadas con este proyecto:
- Visita el canal de YouTube: [@CódigoBiomedicoES](https://www.youtube.com/c/CódigoBiomedicoES)
- Abre un issue en este repositorio
- Contacta directamente al autor

## 🔐 Disclaimer

**Recuerda:** Este análisis y modelo son educativos. Para aplicaciones clínicas reales:
- Consulta siempre con profesionales de la salud licenciados
- No uses este modelo como diagnóstico médico definitivo
- Valida con datos médicos reales y expertos clínicos

---

**Hecho con ❤️ por la comunidad de análisis de datos biomédicos**

*Última actualización: 2026*
