import pandas as pd
import joblib
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

# Load processed telemetry metrics
df = pd.read_csv("data/processed/leclerc_singapore_2024_metrics.csv")

# Simulate 'health' label for now (later we’ll replace with real data)
# For example, label laps with low RPM stability or overlap as “Warning”
df['HealthStatus'] = 'Healthy'
df.loc[df['RPM_Stability_Index'] > 0.0007, 'HealthStatus'] = 'Warning'
df.loc[df['Throttle_Brake_Overlap'] > 0.5, 'HealthStatus'] = 'PotentialFailure'

# Select features
features = ['Speed_mean', 'Throttle_mean', 'Brake_mean', 'RPM_mean', 'RPM_std', 'RPM_Stability_Index']
X = df[features]
y = df['HealthStatus']

# Split and train
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))

y_pred = model.predict(X_test)
cm = confusion_matrix(y_test, y_pred, labels=model.classes_)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=model.classes_)
disp.plot()
plt.title("Power Unit Health - Confusion Matrix")
plt.show()

# Save model
joblib.dump(model, "models/pu_health_model.pkl")
print("✅ Model saved to models/pu_health_model.pkl")
