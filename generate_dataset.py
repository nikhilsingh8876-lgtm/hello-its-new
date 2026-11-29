import pandas as pd
import numpy as np
import os

# Generate sample disaster data
np.random.seed(42)

data = []

disasters = ["Flood", "Forest Fire", "Landslide", "Cyclone"]

for i in range(1000):

    disaster = np.random.choice(disasters)

    rainfall = np.random.randint(0, 400)
    temperature = np.random.randint(10, 50)
    humidity = np.random.randint(20, 100)
    wind_speed = np.random.randint(0, 200)
    soil_moisture = np.random.randint(10, 100)
    seismic_activity = round(np.random.uniform(0, 7), 2)
    pressure = np.random.randint(880, 1030)

    # Calculate sample risk level
    if disaster == "Flood":
        risk = "High" if rainfall > 200 else "Low"

    elif disaster == "Forest Fire":
        risk = "High" if temperature > 35 and humidity < 40 else "Low"

    elif disaster == "Landslide":
        risk = "High" if rainfall > 200 and soil_moisture > 70 else "Low"

    else:
        risk = "High" if wind_speed > 120 and pressure < 970 else "Low"

    data.append([
        disaster, rainfall, temperature, humidity,
        wind_speed, soil_moisture, seismic_activity,
        pressure, risk
    ])

# Create a DataFrame
columns = [
    "Disaster_Type",
    "Rainfall_mm",
    "Temperature_C",
    "Humidity_Percent",
    "Wind_Speed_kmh",
    "Soil_Moisture_Percent",
    "Seismic_Activity",
    "Pressure_hPa",
    "Risk_Level"
]

df = pd.DataFrame(data, columns=columns)

# Create dataset folder if it does not exist
os.makedirs("dataset", exist_ok=True)

# Save CSV file
df.to_csv("dataset/disaster_data.csv", index=False)

print("Disaster dataset generated successfully!")
print(df.head())
print("\nTotal records:", len(df))