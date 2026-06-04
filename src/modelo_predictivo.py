import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
import joblib

class ModeloCardio:
    def __init__(self):
        self.modelo= LogisticRegression(max_iter=1000)
        self.entrenando= False
        self.info_test=None
        self.prediccion_test=None
        
    def entrenar(self, ruta):
        datos=pd.read_csv(ruta)
        info=datos[["age", "ap_hi", "ap_lo", "cholesterol", "gluc", "bmi"]]
        prediccion=datos["cardio"]
        
        info_train, info_test, prediccion_train, prediccion_test= train_test_split(info, prediccion, test_size=0.2, random_state=16)
        
        self.info_test=info_test
        self.prediccion_test=prediccion_test
        
        self.modelo.fit(info_train, prediccion_train)
        self.entrenando=True
        
        acs= accuracy_score(prediccion_test, self.modelo.predict(info_test))
        print(f"modelo entrenado con una precision de {acs*100:.2f}%")
        
        
    def matriz(self):
        if not self.entrenando:
            print("entrena el modelo con la funcion entrenar")
            return
        
        predicciones= self.modelo.predict(self.info_test)
        matriz=confusion_matrix(self.prediccion_test, predicciones)
        
        plt.figure(figsize=(8,7))
        sns.heatmap(matriz, annot=True, fmt="d", cmap="Blues")
        plt.title("matriz de confusion")
        plt.show()
        
    def predecir_paciente(self, edad, imc, sistolica, diastolica, colesterol, glucosa):
    
        if not self.entrenando:
            print("entrena el modelo con la funcion entrenar")
            return
        
        datos_paciente= pd.DataFrame({
            "age":[edad],
            "ap_hi":[sistolica],
            "ap_lo":[diastolica],
            "cholesterol":[colesterol],
            "gluc": [glucosa],
            "bmi": [imc]     
        })
        
        prediccion= self.modelo.predict(datos_paciente)[0]
        
        if prediccion==1:
            return "paciente enfermo"
        else:
            return "paciente sano"
            
    def guardar_modelo(self, nombre="modelo_cardio.pkl"):
        if self.entrenando:
            joblib.dump(self, nombre)
            print("se ha guardado el modelo con exito")
        else:
            print("entra el modelo")