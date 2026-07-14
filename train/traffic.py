import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("datasets/traffic/smart_traffic_management_dataset.csv")

# Extract date/time features
df["timestamp"] = pd.to_datetime(df["timestamp"])
df["hour"] = df["timestamp"].dt.hour
df["day"] = df["timestamp"].dt.day
df["month"] = df["timestamp"].dt.month

# Encode categorical columns
weather_encoder = LabelEncoder()
signal_encoder = LabelEncoder()

df["weather_condition"] = weather_encoder.fit_transform(df["weather_condition"])
df["signal_status"] = signal_encoder.fit_transform(df["signal_status"])

# Features
X = df[
    [
        "location_id",
        "hour",
        "day",
        "month",
        "traffic_volume",
        "avg_vehicle_speed",
        "vehicle_count_cars",
        "vehicle_count_trucks",
        "vehicle_count_bikes",
        "weather_condition",
        "temperature",
        "humidity",
        "accident_reported",
    ]
]

# Target
y = df["signal_status"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Test
pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, pred))

# Save
joblib.dump(model, "models/traffic_model.pkl")
joblib.dump(weather_encoder, "models/weather_encoder.pkl")
joblib.dump(signal_encoder, "models/signal_encoder.pkl")

print("Traffic Model Saved Successfully!")