# 🏥 AI-Powered Diabetes Risk Predictor

An interactive, responsive, and visually stunning Flask web application powered by Machine Learning to predict the risk of diabetes based on clinical metrics. Designed with a warm, professional medical aesthetic, this tool helps users assess their risk profile and provides actionable lifestyle recommendations.

---

## ✨ Features

- **🧠 Machine Learning Engine**: Integrates a pre-trained predictive model and standard scaler to evaluate health parameters.
- **🎨 Warm Medical Aesthetic**: Designed with an elegant, responsive UI using custom HSL palettes, glassmorphism cards, CSS gradients, dynamic hover effects, and modern icons.
- **📊 3 Fully Interactive Pages**:
  - **Landing Page**: Visual introduction, 3-step explanatory flow, quick facts, and interactive call-to-actions.
  - **About the Model**: Detailed breakdown of the ML pipeline, dataset analytics, and normal health parameter ranges.
  - **Predictor Page**: Dynamic glassmorphism input form with live input guidelines, interactive range validation, and a custom CSS **Risk Gauge** visualizer.
- **🔒 Robust Input Validation**: Front-end range checks to ensure clinical parameters (e.g., blood pressure, glucose, BMI) remain within plausible physiological boundaries.
- **🛡️ Warning & Feature Name Resolution**: Zero console/terminal warnings (fully optimized using pandas DataFrame inputs to match training schema).

---

## 🛠️ Technology Stack

- **Backend**: Python, Flask, Pandas, NumPy, Scikit-Learn, Pickle
- **Frontend**: HTML5 (Semantic Structure), CSS3 (Modern Flexbox/Grid, Keyframe Animations, Custom Glassmorphism variables), JavaScript (Scroll-Reveal Observers, form interactivity)
- **Data Source**: Pima Indians Diabetes Dataset

---

## 📂 Project Structure

```text
DIABETES_PREDICTION/
│
├── dataset/
│   └── diabetes.csv             # Raw Pima Indians Dataset
│
├── models/
│   ├── modelForPrediction.pkl   # Pre-trained Predictive Classifier
│   └── standardScaler.pkl       # Fitted StandardScaler instance
│
├── static/
│   └── css/
│       └── style.css            # Master stylesheet with premium UI variables
│
├── templates/
│   ├── base.html                # Navigation, footer, and structural layout
│   ├── index.html               # Visual landing page
│   ├── home.html                # About page (pipeline stats, metrics)
│   └── single_prediction.html   # Predicition form & custom results gauge
│
├── application.py               # Flask Server & Prediction Engine
├── requirements.txt             # Project dependencies list
└── README.md                    # Project documentation
```

---

## 🚀 Getting Started

Follow these instructions to set up and run the project locally on your machine.

### 📋 Prerequisites

Ensure you have **Python 3.8+** installed on your system.

### ⚙️ Installation

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/aryann13/Diabetes_Prediction.git
   cd Diabetes_Prediction
   ```

2. **Set Up a Virtual Environment (Optional but Recommended)**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### 🏃 Running the Application

Start the local Flask development server:
```bash
python application.py
```

Once the server is running, open your web browser and navigate to:
```text
http://127.0.0.1:5000/
```

---

## 🔬 Model & Clinical Parameters Explained

The predictor calculates diabetes risk using 8 vital clinical parameters:

1. **Pregnancies**: Number of times pregnant.
2. **Glucose**: Plasma glucose concentration (2 hours in an oral glucose tolerance test).
3. **Blood Pressure**: Diastolic blood pressure (mm Hg).
4. **Skin Thickness**: Triceps skin fold thickness (mm).
5. **Insulin**: 2-Hour serum insulin (mu U/ml).
6. **BMI**: Body Mass Index (weight in kg / (height in m)²).
7. **Diabetes Pedigree Function (DPF)**: A score that evaluates diabetes likelihood based on family history.
8. **Age**: Age in years.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/aryann13/Diabetes_Prediction/issues).

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.
