from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

model = joblib.load("flood_model.pkl")

@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None

    if request.method == "POST":

        data = [
            float(request.form["rainfall_24h"]),
            float(request.form["rainfall_3day"]),
            float(request.form["river_level"]),
            float(request.form["soil_moisture"]),
            float(request.form["temperature"]),
            float(request.form["humidity"]),
            float(request.form["wind_speed"]),
            float(request.form["pressure"])
        ]

        data = np.array([data])

        result = model.predict(data)

        if result[0] == 1:
            prediction = "⚠ High Flood Risk"
        else:
            prediction = "✅ No Flood Risk"

    return render_template("index.html", prediction=prediction)


if __name__ == "__main__":
    app.run(debug=True)