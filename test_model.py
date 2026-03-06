import joblib
import numpy as np

# Load trained model
model = joblib.load("flood_model.pkl")

print("\n--- Flood Prediction Test ---")

rainfall_24h = float(input("Enter Rainfall in last 24h (mm): "))
rainfall_3day = float(input("Enter Rainfall 3-day avg (mm): "))
river_level = float(input("Enter River Level (m): "))
soil_moisture = float(input("Enter Soil Moisture (%): "))
temperature = float(input("Enter Temperature (°C): "))
humidity = float(input("Enter Humidity (%): "))
wind_speed = float(input("Enter Wind Speed (km/h): "))
pressure = float(input("Enter Pressure (hPa): "))

data = np.array([[rainfall_24h,
                  rainfall_3day,
                  river_level,
                  soil_moisture,
                  temperature,
                  humidity,
                  wind_speed,
                  pressure]])

prediction = model.predict(data)

if prediction[0] == 1:
    print("\n⚠ Flood Risk Detected!")
else:
    print("\n✅ No Flood Risk")