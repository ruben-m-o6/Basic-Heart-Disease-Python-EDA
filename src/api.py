from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd


# 1. Cargamos el modelo (que es una instancia de tu clase)
modelo_cargado = joblib.load('modelo_cardio.pkl')

# 2. El formulario que pedirá la API
class DatosPaciente(BaseModel):
    edad: int
    imc: float
    sistolica: int
    diastolica: int
    colesterol: int
    glucosa: int

app = FastAPI(
    title="Código Biomédico: API Cardiovascular",
    description="## API para la predicción de riesgo cardíaco basada en Machine Learning",
    version="1.0.0"
)

@app.get("/", tags=["Inicio"])
def home():
    return {
        "mensaje": "Bienvenido a la API de Código Biomédico",
        "sistema": "Detección de Riesgo Cardiovascular",
        "instrucciones": "Visita /docs para probar el modelo interactuando con Swagger UI",
        "estado_modelo": "Cargado correctamente"
    }

@app.post("/predecir", tags=["Prediccion"])
def predecir(p: DatosPaciente):
    # USAMOS TU FUNCIÓN ORIGINAL DE LA CLASE
    # No hace falta crear el DataFrame aquí, porque TU CLASE ya lo hace dentro
    resultado = modelo_cargado.predecir_paciente(
        edad=p.edad, 
        imc=p.imc, 
        sistolica=p.sistolica, 
        diastolica=p.diastolica, 
        colesterol=p.colesterol, 
        glucosa=p.glucosa
    )
    
    # Devolvemos lo que tu función diga ("paciente enfermo" o "paciente sano")
    return {"resultado": resultado, "fiabilidad": "72%"}