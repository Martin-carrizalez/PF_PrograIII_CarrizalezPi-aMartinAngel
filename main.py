import  modelo
import os
import numpy as np
import tensorflow
import keras


modelo.entrenar_modelo()

RUTA_MODELO="modelo_entrenado.keras"

def guardar_modelo(modelo_entrenado, ruta):
    modelo_entrenado.save(ruta)
    print(f"Modelo guardado en {os.baspath(ruta)}")

def cargar_modelo(ruta=RUTA_MODELO):
    if os.path.exists(ruta):
        modelo_cargado = keras.models.load_model(ruta)
        print(f"Modelo cargado desde {os.baspath(ruta)}")
        return modelo_cargado
    else:
        print(f"No se encontró el archivo en {os.baspath(ruta)}")
        return None
    
def prediccion(modelo):
   resultado = modelo.predict([100.0])
   print(f"El resultado de la predicción es: {resultado}")


if __name__ == "__main__":
    modelo_entrenado, historial = modelo.entrenar_modelo()
    guardar_modelo(modelo_entrenado, RUTA_MODELO)
    modelo_cargado = cargar_modelo(RUTA_MODELO)
    if modelo_cargado:
        prediccion(modelo_cargado)
    
