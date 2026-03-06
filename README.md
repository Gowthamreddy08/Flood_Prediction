# 🌊 Flood Prediction System using Machine Learning

## 📌 Project Overview

This project is a **Flood Prediction System** that uses Machine Learning to predict the risk of flooding based on environmental parameters such as rainfall, river level, soil moisture, humidity, and other weather-related factors.

The system trains multiple machine learning models and selects the best-performing model to predict flood risk. The trained model is deployed through a **Flask-based web application** where users can input environmental data and receive a prediction.

---

## 🚀 Features

* Machine Learning based flood prediction
* Multiple algorithms comparison
* Automatic best model selection
* Web interface for user input
* Real-time flood risk prediction
* Reset button for quick testing

---

## 🧠 Machine Learning Algorithms Used

* K-Nearest Neighbors (KNN)
* Random Forest
* Support Vector Machine (SVM)

The system evaluates the performance of each model and selects the one with the **highest accuracy**.

---

## 📊 Dataset

The dataset contains environmental and weather-related parameters used to determine flood risk.

### Example Features

* Rainfall (Last 24 hours)
* Rainfall (3-day average)
* River Level
* Soil Moisture
* Temperature
* Humidity
* Wind Speed
* Atmospheric Pressure

Target variable:

* **Flood (0 = No Flood, 1 = Flood)**

---

## 🖥️ Technologies Used

* Python
* Flask
* Scikit-learn
* Pandas
* NumPy
* Joblib
* HTML / CSS

---

## 📁 Project Structure

```
Flood-Prediction-ML
│
├── flood_dataset_enhanced.csv
├── train_model.py
├── test_model.py
├── flood_model.pkl
├── app.py
│
└── templates
      └── index.html
```

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```
git clone https://github.com/yourusername/flood-prediction-ml.git
```

### 2️⃣ Navigate to project folder

```
cd flood-prediction-ml
```

### 3️⃣ Install dependencies

```
pip install pandas scikit-learn numpy flask joblib
```

---

## ▶️ Run the Application

Start the Flask web application:

```
python app.py
```

Open your browser and go to:

```
http://127.0.0.1:5000
```

---

## 📷 Application Interface

The user can enter environmental data through the web interface to predict flood risk.

Input fields include:

* Rainfall (24h)
* Rainfall (3-day average)
* River Level
* Soil Moisture
* Temperature
* Humidity
* Wind Speed
* Pressure

The system will display:

```
⚠ Flood Risk Detected
or
✅ No Flood Risk
```

---

## 📈 Model Training

To retrain the model:

```
python train_model.py
```

To test prediction via terminal:

```
python test_model.py
```

---

## 🎯 Future Improvements

* Add flood probability percentage
* Visual dashboard with graphs
* Real-time weather API integration
* Geographic flood mapping

---

## 👨‍💻 Author

Gowtham Reddy Venuthurla

---

## ⭐ If you like this project

Please consider giving the repository a **star** on GitHub.
