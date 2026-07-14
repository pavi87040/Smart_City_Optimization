import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Load Dataset
df = pd.read_csv("datasets/water/household_water_consumption.csv")
# Create Year from Date
df["Date"] = pd.to_datetime(df["Date"])
df["Year"] = df["Date"].dt.year

# Features
X = df[
    [
        "Bathroom_Liters",
        "Kitchen_Liters",
        "Laundry_Liters",
        "Gardening_Liters",
        "Year"
    ]
]

# Target
y = df["Total_Liters"]

# Split Data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Predictions
pred = model.predict(X_test)

print("MAE :", mean_absolute_error(y_test, pred))
print("R2 Score :", r2_score(y_test, pred))

# Save Model
joblib.dump(model, "models/water_model.pkl")

print("Water Model Saved Successfully!")