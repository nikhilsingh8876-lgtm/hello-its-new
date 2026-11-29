import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
data = pd.read_csv(r"D:\AI in disaster management\dataset\disaster_data_v2.csv")
print(data.columns.tolist())

# Separate input and output
X = data[["Rainfall_mm", "Temperature_C", "Humidity_Percent", "Wind_Speed_kmh", "Soil_Moisture_Percent","Seismic_Activity","Pressure_hPa"]]
y = data["Disaster_Type"]
print("\nAverage environmental values by disaster:")
print(data.groupby("Disaster_Type")[[
    "Rainfall_mm",
    "Temperature_C",
    "Humidity_Percent",
    "Wind_Speed_kmh",
    "Soil_Moisture_Percent",
    "Seismic_Activity",
    "Pressure_hPa"
]].mean().round(2))
print("\nDisaster category counts:")
print(y.value_counts())

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create AI model
model = RandomForestClassifier(n_estimators=100, random_state=42)

# Train model
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)
from sklearn.metrics import classification_report, confusion_matrix

print("\nClassification Report:")
print(classification_report(y_test, predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

accuracy = accuracy_score(y_test, predictions)
print("Model Accuracy:", accuracy)

# Save model
joblib.dump(model, "disaster_model_v2.pkl")

print("Model trained and saved successfully!")