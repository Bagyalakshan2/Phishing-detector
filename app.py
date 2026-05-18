from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
from model import extract_features

app = Flask(__name__)
CORS(app)

model = joblib.load("model.pkl")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.json or {}
    url = data.get("url", "")

    features = extract_features(url)
    df = pd.DataFrame([features])

    prediction = model.predict(df)[0]

    if hasattr(model, "predict_proba"):
        prob = model.predict_proba(df)[0][1]
    else:
        prob = 0.5

    return jsonify({
        "url": url,
        "result": "Phishing" if prediction == 1 else "Safe",
        "risk_score": round(float(prob), 2)
    })


@app.route("/")
def home():
    return "API Running"


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)