# 🌊 FloodSense: Machine Learning Flood Prediction System

<div align="center">

[![Live Demo](https://img.shields.io/badge/Live_Demo-Render-46E3B7?style=for-the-badge&logo=render&logoColor=white)](https://flood-prediction-56rr.onrender.com)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web_App-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine_Learning-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Scientific_Computing-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

**An intelligent early-warning disaster prediction platform that evaluates real-time hydrological and meteorological parameters to predict flood risks using comparative machine learning models.**

[Live Demo](https://flood-prediction-56rr.onrender.com) •
[Key Features](#-key-features) •
[System Pipeline](#-system-pipeline) •
[ML Algorithms](#-machine-learning-architecture) •
[Input Parameters](#-dataset--input-parameters) •
[Quickstart](#-quickstart--installation) •
[How to Run](#-how-to-run) •
[Roadmap](#-future-roadmap)

</div>

---

## 🌐 Live Deployment

| Service | Platform | URL | Status |
| :--- | :--- | :--- | :--- |
| **Production Web App** | **Render** | [https://flood-prediction-56rr.onrender.com](https://flood-prediction-56rr.onrender.com) | ![Active](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square) |

---

## 📌 Project Overview

Floods cause catastrophic infrastructural damage and human displacement every year. Traditional rule-based flood forecasting often fails to capture the non-linear relationships between antecedent rainfall, soil saturation, and atmospheric shifts.

**FloodSense** is an end-to-end Machine Learning web application that predicts flood vulnerability from environmental and hydrological inputs. The system trains and benchmarks multiple classification algorithms (**Random Forest**, **Support Vector Machines**, and **K-Nearest Neighbors**), automatically exports the highest-performing model, and serves predictions in real time through an interactive, responsive **Flask web dashboard** deployed on **Render**.

---

## 🚀 Key Features

- 🧠 **Multi-Model Comparative Training:** Evaluates Random Forest, SVM, and KNN classifiers to select the best-performing model.
- ⚡ **Real-Time Web Inference:** Instant binary classification (`⚠️ Flood Risk Detected` vs `✅ No Flood Risk`).
- 📊 **Multi-Factor Environmental Analysis:** Analyzes 8 meteorological and hydrological features including cumulative 3-day rainfall, river stage, and soil moisture saturation.
- 🔄 **One-Click Reset & Testing:** Fast user interface with pre-built form validation and reset controls for rapid scenario simulation.
- 📦 **Serialized Model Pipeline:** Clean serialization and loading using `joblib` for low-latency inference.
- 🖥️ **CLI & Web Dual Interface:** Supports both terminal-based CLI testing (`test_model.py`) and full browser UI interaction (`app.py`).

---

## 🔄 System Pipeline

```text
       Hydrological & Meteorological Sensor Inputs
 (Rainfall, River Level, Soil Moisture, Humidity, Pressure)
                            │
                            ▼
            ┌──────────────────────────────┐
            │  1. Data Ingestion & Scaling │
            │     Pandas / Scikit-Learn    │
            └──────────────┬───────────────┘
                            │
                            ▼
            ┌──────────────────────────────┐
            │  2. Multi-Model Benchmark    │
            │  • Random Forest Classifier  │
            │  • Support Vector Machine    │
            │  • K-Nearest Neighbors (KNN) │
            └──────────────┬───────────────┘
                            │
                            ▼
            ┌──────────────────────────────┐
            │  3. Model Evaluation & Pick  │
            │     Highest Accuracy Model   │
            └──────────────┬───────────────┘
                            │
                            ▼
            ┌──────────────────────────────┐
            │  4. Export (flood_model.pkl) │
            │     Joblib Serialization     │
            └──────────────┬───────────────┘
                            │
            ┌───────────────┴───────────────┐
            ▼                               ▼
  ┌──────────────────┐            ┌──────────────────┐
  │  Flask Web App   │            │  CLI Test Suite  │
  │ (Render / Local) │            │ (test_model.py)  │
  └────────┬─────────┘            └──────────────────┘
           │
           ▼
  ┌──────────────────────────────────────────────────┐
  │ Result: [⚠️ Flood Risk Detected] / [✅ No Flood] │
  └──────────────────────────────────────────────────┘
```

---

## 🧠 Machine Learning Architecture

The pipeline compares three distinct machine learning classifiers on the enhanced flood dataset:

| Algorithm | Model Characteristics | Best For |
| :--- | :--- | :--- |
| **Random Forest (Ensemble)** | Non-linear tree ensemble with bootstrap aggregation | Complex feature interactions & preventing overfitting |
| **Support Vector Machine (SVM)** | Maximum-margin hyperplane separation with RBF kernel | High-dimensional boundary classification |
| **K-Nearest Neighbors (KNN)** | Instance-based Euclidean distance classification | Local cluster-based similarity detection |

```
Training Protocol:
Dataset Split  ──► 80% Train | 20% Test
Evaluation     ──► Accuracy, Precision, Recall, F1-Score
Export Format  ──► joblib binary dump ('flood_model.pkl')
```

---

## 📊 Dataset & Input Parameters

The model evaluates **8 core environmental parameters** to classify flood risk:

| # | Feature Name | Description | Units | Typical Range |
| :-: | :--- | :--- | :---: | :---: |
| **1** | **Rainfall (24h)** | Cumulative precipitation in the last 24 hours | mm | $0.0 - 300.0$ |
| **2** | **Rainfall (3-Day Avg)** | Rolling 3-day average rainfall index | mm | $0.0 - 250.0$ |
| **3** | **River Level** | Real-time water height above baseline | meters | $0.5 - 15.0$ |
| **4** | **Soil Moisture** | Volumetric water content in topsoil | % | $10 - 100\%$ |
| **5** | **Temperature** | Ambient air temperature | °C | $10.0 - 45.0$ |
| **6** | **Humidity** | Relative atmospheric moisture | % | $20 - 100\%$ |
| **7** | **Wind Speed** | Average surface wind speed | km/h | $0.0 - 120.0$ |
| **8** | **Atmospheric Pressure** | Barometric pressure reading | hPa | $950 - 1050$ |

### Target Variable:
- **`0`**: `No Flood Risk` (Safe conditions)
- **`1`**: `Flood Risk Detected` (High probability of inundation)

---

## 📁 Project Directory Structure

```text
Flood-Prediction-ML/
│
├── flood_dataset_enhanced.csv      # Raw & preprocessed environmental dataset
├── train_model.py                  # Training, cross-validation & model selection
├── test_model.py                   # Terminal inference testing script
├── flood_model.pkl                 # Serialized best-performing ML model
├── app.py                          # Flask backend web application
│
└── templates/
    └── index.html                  # Responsive UI with interactive input form
```

---

## ⚙️ Quickstart & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/flood-prediction-ml.git
cd flood-prediction-ml
```

### 2. Create and Activate a Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install pandas scikit-learn numpy flask joblib
```

---

## ▶️ How to Run

### 1. Run the Flask Web Application
```bash
python app.py
```
Open your browser and navigate to:
```
http://127.0.0.1:5000
```

### 2. Run CLI Model Inference Test
To test predictions directly from the command line:
```bash
python test_model.py
```

### 3. Retrain the Machine Learning Model
To retrain on new data and regenerate `flood_model.pkl`:
```bash
python train_model.py
```

---

## 📷 Application Interface & Outputs

Users input environmental readings through the web dashboard to receive instant predictions:

```
+-------------------------------------------------------------+
|               🌊 FLOOD RISK PREDICTION SYSTEM               |
+-------------------------------------------------------------+
|  [24h Rain: 180mm]   [3-Day Avg: 140mm]   [River Lvl: 8.5m] |
|  [Soil Moist: 92%]   [Temp: 24°C]         [Humidity: 95%]   |
|  [Wind: 45 km/h]     [Pressure: 980 hPa]                    |
|                                                             |
|          [   PREDICT FLOOD RISK   ]    [   RESET   ]        |
+-------------------------------------------------------------+
|                                                             |
|              ⚠️ STATUS: FLOOD RISK DETECTED                 |
|                                                             |
+-------------------------------------------------------------+
```

---

## 🎯 Future Roadmap

- [ ] **Probabilistic Scoring:** Add percentage-based confidence scores (e.g., `87% Flood Probability`).
- [ ] **Live Weather API Integration:** Automatically fetch real-time weather data using OpenWeatherMap API based on city/coordinates.
- [ ] **Interactive GIS Mapping:** Visualize regional inundation zones using Leaflet / Mapbox.
- [ ] **Deep Learning Models:** Benchmark with LSTM / GRU time-series models for sequential multi-day flood progression.

---

## 👨‍💻 Author

**Gowtham Reddy Venuthurla**
- GitHub: [@Gowthamreddy08](https://github.com/Gowthamreddy08)
- Live Deployment: [https://flood-prediction-56rr.onrender.com](https://flood-prediction-56rr.onrender.com)

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

<div align="center">
  <sub>⭐ If you find this project helpful, please consider starring the repository!</sub>
</div>
