import numpy as np

def predict_fire(preprocessed):
    scaled_sample = preprocessed.get("scaled_sample", [])
    if not scaled_sample:
        return {
            "fire_risk_score": 0.0,
            "risk_level": "Low",
            "reason": "No input features available"
        }

    # Convert to numpy for processing
    features = np.array(scaled_sample)

    # Placeholder logic for fire risk score: just average the input values
    risk_score = float(np.mean(features))

    # Classify risk level
    if risk_score > 0.7:
        risk = "High"
    elif risk_score > 0.4:
        risk = "Moderate"
    else:
        risk = "Low"

    return {
        "fire_risk_score": round(risk_score, 2),
        "risk_level": risk
    }
