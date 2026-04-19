import tensorflow as tf
import numpy as np

def entrenar_modelo():
    celcius = np.array([0, 10, 20, 30, 40], dtype=float)
    fahrenheit = np.array([32, 50, 68, 86, 104], dtype=float)

    capa= tf.keras.layers.Dense(units=1, input_shape=[1])
    modelo = tf.keras.Sequential([capa])

    modelo.compile(
        optimizer=tf.keras.optimizers.Adam(0.1),
        loss='mean_squared_error'
        )

    print("Entrenando modelo...")
    historial = modelo.fit(celcius, fahrenheit, epochs=500, verbose=False)
    print("Modelo entrenado!")
    return modelo, historial