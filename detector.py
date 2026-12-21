import joblib
from pathlib import Path


# Find the project directory
BASE_DIR = Path(__file__).resolve().parent

# Load the trained ML model
model = joblib.load(
    BASE_DIR / "models" / "jobshield_model.pkl"
)

# Load the TF-IDF vectorizer
tfidf = joblib.load(
    BASE_DIR / "models" / "tfidf_vectorizer.pkl"
)


def analyse_job(description):

    text = description.lower()

    warning_signals = []

    # 1. Check for payment requests
    payment_words = [
        "registration fee",
        "processing fee",
        "security deposit",
        "pay to apply",
        "training fee"
    ]

    for word in payment_words:
        if word in text:
            warning_signals.append(
                f"Payment-related warning: '{word}'"
            )

    # 2. Check for suspicious promises
    suspicious_promises = [
        "earn money instantly",
        "guaranteed job",
        "no interview required",
        "work 1 hour daily",
        "unlimited income"
    ]

    for word in suspicious_promises:
        if word in text:
            warning_signals.append(
                f"Unrealistic promise: '{word}'"
            )

    # 3. Check for urgency
    urgency_words = [
        "apply immediately",
        "limited vacancies",
        "urgent hiring",
        "hurry up"
    ]

    for word in urgency_words:
        if word in text:
            warning_signals.append(
                f"Urgency warning: '{word}'"
            )

    # 4. Machine Learning Analysis

    text_vector = tfidf.transform([description])

    prediction = model.predict(text_vector)[0]

    probabilities = model.predict_proba(text_vector)[0]

    fraud_probability = probabilities[1] * 100

    if prediction == 1:
        ml_result = "Potentially Fraudulent"
    else:
        ml_result = "Likely Legitimate"

    # 5. Calculate rule-based risk score

    score = len(warning_signals) * 25

    if score >= 50:
        risk = "HIGH"
    elif score >= 25:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return {
        "risk": risk,
        "score": min(score, 100),
        "warnings": warning_signals,
        "ml_prediction": ml_result,
        "fraud_probability": round(fraud_probability, 2)
    }