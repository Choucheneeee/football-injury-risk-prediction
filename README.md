#  Football Injury Risk Prediction System

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-green)
![Streamlit](https://img.shields.io/badge/Deployment-Streamlit-red)
![Sports Analytics](https://img.shields.io/badge/Domain-Sports%20Analytics-orange)

A Machine Learning-powered **sports analytics project** that predicts short-term injury risk in football players using **wellness monitoring** and **training workload metrics**.

This project combines **sports science, machine learning, injury prevention, and health analytics** to help coaches and sports scientists proactively identify athletes at higher injury risk.

---

#  Project Overview

In football, injuries significantly affect:

- Player performance
- Match availability
- Team outcomes
- Long-term athlete health

Many injuries are associated with:

 Excessive training load  
 Poor recovery  
 Fatigue accumulation  
 Inadequate sleep  
 High soreness levels

This project predicts whether a player is likely to sustain an injury within the **next 14 days**, allowing preventive intervention.

---

#  Machine Learning Pipeline

The project follows a complete machine learning workflow:

```text
Raw Football Monitoring Data
              ↓
      Data Preprocessing
              ↓
      Feature Engineering
              ↓
     SMOTE Class Balancing
              ↓
        Model Training
(Logistic Regression, RF, XGB, DT)
              ↓
     Best Model Selection
        (Random Forest)
              ↓
      Streamlit Deployment
```

---

#  Dataset

The project uses the **SoccerMon Dataset (Polish Football Players)** containing longitudinal football player monitoring data.

## Wellness Metrics
- Fatigue
- Readiness
- Soreness
- Mood
- Stress
- Sleep Duration
- Sleep Quality

## Training Load Metrics
- Daily Load
- Weekly Load
- ACWR (Acute:Chronic Workload Ratio)
- ATL
- CTL (28 & 42 Days)
- Monotony
- Strain

## Injury Records
Historical player injury logs were used to generate prediction labels.

---

#  Feature Engineering

The following engineered features were created:

- Rolling averages (7, 14, 28, 42 days)
- Rolling standard deviations
- Personalized baseline deviations
- Workload spike indicators
- Recent injury flags
- Wellness trend indicators

### Prediction Target

**1 → Injury expected within next 14 days**  
**0 → No injury risk**

---

#  Handling Class Imbalance

Football injury events are relatively rare.

To improve model learning, the project uses:

### SMOTE (Synthetic Minority Oversampling Technique)

This improves minority class representation and increases predictive performance.

---

#  Models Used

The following machine learning models were implemented and evaluated:

- Logistic Regression
- Random Forest
- XGBoost
- Decision Tree

### Final Deployment Model:
 **Random Forest Classifier**

Reason for selection:
- Strong predictive performance
- Handles nonlinear relationships
- Reduced overfitting
- Good interpretability

---

#  Application Screenshots

## Home Interface

![Home Interface](screenshots/interface/home_interface.jpeg)

---

##  High Injury Risk Prediction

![High Risk 1](screenshots/high-risk/high_risk_1.jpeg)

![High Risk 2](screenshots/high-risk/high_risk_2.jpeg)

---

##  Moderate Injury Risk Prediction

![Moderate Risk 1](screenshots/moderate-risk/moderate_risk_1.jpeg)

---

##  Low Injury Risk Prediction

![Low Risk 1](screenshots/low-risk/low_risk_1.jpeg)

---

##  Model Evaluation

### Confusion Matrix

![Confusion Matrix](screenshots/diagrams/confusion_matrix.jpeg)

Since football injuries are relatively rare events, recall and precision were prioritized over simple accuracy to reduce missed injury predictions.

---

#  Streamlit Injury Prediction App

A lightweight **Streamlit application** was developed for practical demonstration.

### User Inputs
- Readiness
- Fatigue
- Soreness
- Sleep Duration
- ACWR
- Recent Injury History

### Risk Output
The system predicts:

🟢 Low Risk  
🟡 Moderate Risk  
🔴 High Risk

along with:

- Risk explanations
- Condition visualization
- Recovery insights

---

#  Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Streamlit
- Matplotlib
- Seaborn
- Imbalanced-Learn (SMOTE)

---

#  Project Structure

```text
football-injury-risk-prediction/
│── app/
│   └── app.py
│
│── data/
│
│── models/
│   ├── rf_model.pkl
│   ├── feature_columns.pkl
│   └── feature_means.pkl
│
│── notebooks/
│   └── injury_prediction_analysis.ipynb
│
│── screenshots/
│
│── requirements.txt
│── README.md
```

---

#  Installation & Usage

### Clone Repository

```bash
git clone https://github.com/lazarr16/football-injury-risk-prediction.git
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Streamlit App

```bash
streamlit run app/app.py
```

---

#  Future Scope

Potential future improvements:

- Real-time injury monitoring dashboard
- GPS tracking integration
- Wearable sensor integration
- Deep learning time-series forecasting
- Personalized player recommendations

---

#  Author

**Aamir Khan**  
MSc Data Science Student  
Sports Analytics | Machine Learning | AI