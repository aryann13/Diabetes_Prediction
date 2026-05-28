from flask import Flask, render_template, request
import pickle
import numpy as np
import pandas as pd
import os

# ──────────────────────────────────────────────
# Flask App Initialization
# ──────────────────────────────────────────────
application = Flask(__name__)
app = application

# ──────────────────────────────────────────────
# Load Pre-trained Model & Scaler
# ──────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model_path = os.path.join(BASE_DIR, 'models', 'modelForPrediction.pkl')
scaler_path = os.path.join(BASE_DIR, 'models', 'standardScaler.pkl')

with open(model_path, 'rb') as f:
    model = pickle.load(f)

with open(scaler_path, 'rb') as f:
    scaler = pickle.load(f)


# ──────────────────────────────────────────────
# Routes
# ──────────────────────────────────────────────

@app.route('/')
def index():
    """Landing page — hero section with CTA."""
    return render_template('index.html')


@app.route('/home')
def home():
    """Information page — model details, features, and dataset info."""
    return render_template('home.html')


@app.route('/predict', methods=['GET', 'POST'])
def predict():
    """Prediction page — form to enter health data and see results."""
    result = None

    if request.method == 'POST':
        try:
            # Extract the 8 features from the form
            pregnancies = float(request.form.get('pregnancies', 0))
            glucose = float(request.form.get('glucose', 0))
            blood_pressure = float(request.form.get('blood_pressure', 0))
            skin_thickness = float(request.form.get('skin_thickness', 0))
            insulin = float(request.form.get('insulin', 0))
            bmi = float(request.form.get('bmi', 0))
            dpf = float(request.form.get('dpf', 0))
            age = float(request.form.get('age', 0))

            # Build the feature DataFrame (same column names and order as training)
            feature_columns = [
                'Pregnancies', 'Glucose', 'BloodPressure',
                'SkinThickness', 'Insulin', 'BMI',
                'DiabetesPedigreeFunction', 'Age'
            ]
            features = pd.DataFrame([[
                pregnancies, glucose, blood_pressure,
                skin_thickness, insulin, bmi, dpf, age
            ]], columns=feature_columns)

            # Scale using the saved StandardScaler
            scaled_features = scaler.transform(features)

            # Predict
            prediction = model.predict(scaled_features)[0]

            # Get probability for the risk gauge
            try:
                probabilities = model.predict_proba(scaled_features)[0]
                diabetes_probability = round(float(probabilities[1]) * 100, 1)
            except Exception:
                diabetes_probability = 100.0 if prediction == 1 else 0.0

            result = {
                'prediction': int(prediction),
                'label': 'Diabetic' if prediction == 1 else 'Non-Diabetic',
                'risk_level': 'High Risk' if prediction == 1 else 'Low Risk',
                'diabetes_probability': diabetes_probability,
                'input_data': {
                    'Pregnancies': pregnancies,
                    'Glucose (mg/dL)': glucose,
                    'Blood Pressure (mm Hg)': blood_pressure,
                    'Skin Thickness (mm)': skin_thickness,
                    'Insulin (μU/mL)': insulin,
                    'BMI (kg/m²)': bmi,
                    'Diabetes Pedigree Function': dpf,
                    'Age (years)': age,
                },
            }

        except Exception as e:
            result = {'error': str(e)}

    return render_template('single_prediction.html', result=result)


# ──────────────────────────────────────────────
# Run
# ──────────────────────────────────────────────
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
