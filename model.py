import joblib
import numpy as np
import pandas as pd

loaded_model = joblib.load('model/model.pkl')
loaded_scaler_X = joblib.load('model/scaler_X.pkl')
loaded_scaler_y = joblib.load('model/scaler_y.pkl')

# feature_cols = ['sex', 'smoker', 'region_northeast', 'region_northwest', 'region_southeast', 'region_southwest', 'age', 'bmi', 'children']

def predict_price(sex: float, smoker: float, region_northeast: float, region_northwest: float, region_southeast: float, region_southwest: float, age: float, bmi: float, children: float) -> float:
    """
    Predice el costo del seguro basado en las características proporcionadas.

    Args:
        sex (float): 0.0 para femenino, 1.0 para masculino.
        smoker (float): 0.0 para no fumador, 1.0 para fumador.
        region_northeast (float): 1.0 si es noreste, 0.0 en otro caso.
        region_northwest (float): 1.0 si es noroeste, 0.0 en otro caso.
        region_southeast (float): 1.0 si es sureste, 0.0 en otro caso.
        region_southwest (float): 1.0 si es suroeste, 0.0 en otro caso.
        age (float): Edad del asegurado.
        bmi (float): Índice de Masa Corporal del asegurado.
        children (float): Número de hijos a cargo del asegurado.

    Returns:
        float: El costo predicho del seguro.
    """
    # Crear un array con los valores de entrada en el orden correcto
    input_data = np.array([sex, smoker, region_northeast, region_northwest, region_southeast, region_southwest, age, bmi, children]).reshape(1, -1)

    # Escalar las características de entrada usando el scaler_X cargado
    input_scaled = loaded_scaler_X.transform(input_data)

    # Realizar la predicción con el modelo cargado
    predicted_charge_scaled = loaded_model.predict(input_scaled)

    # Invertir la escala de la predicción usando el scaler_y cargado
    predicted_charge = loaded_scaler_y.inverse_transform(predicted_charge_scaled.reshape(-1, 1))

    return predicted_charge[0][0]