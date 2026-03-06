import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC

from sklearn.metrics import accuracy_score, classification_report

# Load dataset
data = pd.read_csv("flood_dataset_enhanced.csv")

# Features and target
X = data.drop("Flood", axis=1)
y = data["Flood"]

# Train Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Models to compare
models = {
    "KNN": KNeighborsClassifier(n_neighbors=5),
    "RandomForest": RandomForestClassifier(n_estimators=100),
    "SVM": SVC()
}

best_model = None
best_accuracy = 0
best_model_name = ""

print("\n--- Model Comparison ---\n")

for name, model in models.items():

    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("model", model)
    ])

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print(f"{name} Accuracy:", accuracy)
    print(classification_report(y_test, predictions))
    print("-------------------------")

    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = pipeline
        best_model_name = name


# Save best model
joblib.dump(best_model, "flood_model.pkl")

print("\nBest Model:", best_model_name)
print("Best Accuracy:", best_accuracy)

print("\nModel saved as flood_model.pkl")