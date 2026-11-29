import joblib
import pandas as pd
from pathlib import Path

# Load the trained AI model
model_path = Path(__file__).resolve().parent.parent / "disaster_model_v2.pkl"
model = joblib.load(model_path)

print("===================================")
print("     AI DISASTER MANAGEMENT")
print("===================================")

print("\nEnter Environmental Readings:\n")

rainfall = float(input("Rainfall (mm): "))
temperature = float(input("Temperature (C): "))
humidity = float(input("Humidity (%): "))
wind = float(input("Wind Speed (km/h): "))
soil = float(input("Soil Moisture (%): "))
seismic = float(input("Seismic Activity: "))
pressure = float(input("Pressure (hPa): "))

# Prepare input for the AI model
input_data = pd.DataFrame([{
    "Rainfall_mm": rainfall,
    "Temperature_C": temperature,
    "Humidity_Percent": humidity,
    "Wind_Speed_kmh": wind,
    "Soil_Moisture_Percent": soil,
    "Seismic_Activity": seismic,
    "Pressure_hPa": pressure
}])

# Predict disaster category
prediction = model.predict(input_data)

print("\n===================================")
print("Predicted Disaster:", prediction[0])
print("===================================")