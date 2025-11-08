import pandas as pd
import joblib
import os

# Load the model
model = joblib.load("models/pu_health_model.pkl")

# Load processed telemetry
data = pd.read_csv("data/processed/leclerc_singapore_2024_metrics.csv")

# ✅ Use the same features as during training
features = ['Speed_mean', 'Throttle_mean', 'Brake_mean', 'RPM_mean', 'RPM_std', 'RPM_Stability_Index']

# Subset the dataframe to only those columns
X = data[features]

# Make predictions
data["PredictedHealth"] = model.predict(X)

# ✅ Ensure predictions folder exists
os.makedirs("data/predictions", exist_ok=True)

# Save and show results
data.to_csv("data/predictions/leclerc_singapore_2024_health.csv", index=False)
print("✅ Predictions saved to data/predictions/leclerc_singapore_2024_health.csv")
print(data[["LapNumber", "PredictedHealth"]].head())
