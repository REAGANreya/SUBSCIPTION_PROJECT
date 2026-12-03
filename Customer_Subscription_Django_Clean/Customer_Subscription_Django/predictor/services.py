from pathlib import Path
import joblib
import pandas as pd
from django.conf import settings

FEATURES = [
    "Age", "Monthly_Income", "Internet_Usage",
    "Previous_Contacts", "Contact_Duration", "Engagement_Score",
]
MODEL_PATH = Path(settings.BASE_DIR) / "selected_model.joblib"
SCALER_PATH = Path(settings.BASE_DIR) / "scaler.joblib"

_model = None
_scaler = None

def load_artifacts():
    global _model, _scaler
    if _model is None or _scaler is None:
        missing = [str(p.name) for p in (MODEL_PATH, SCALER_PATH) if not p.exists()]
        if missing:
            raise FileNotFoundError("Missing model file(s): " + ", ".join(missing))
        _model = joblib.load(MODEL_PATH)
        _scaler = joblib.load(SCALER_PATH)
    return _model, _scaler

def predict_subscription(values):
    model, scaler = load_artifacts()
    row = pd.DataFrame([{
        "Age": int(values["age"]),
        "Monthly_Income": int(values["monthly_income"]),
        "Internet_Usage": float(values["internet_usage"]),
        "Previous_Contacts": int(values["previous_contacts"]),
        "Contact_Duration": float(values["contact_duration"]),
        "Engagement_Score": float(values["engagement_score"]),
    }], columns=FEATURES)
    scaled = scaler.transform(row)
    prediction = int(model.predict(scaled)[0])
    probability = float(model.predict_proba(scaled)[0, 1])
    return {
        "prediction": prediction,
        "probability_subscribed": probability * 100.0,
        "probability_not_subscribed": (1.0 - probability) * 100.0,
    }
