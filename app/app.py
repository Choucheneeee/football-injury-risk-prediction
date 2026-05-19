import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

# ------------------------------
# Load model and helpers
# ------------------------------
model = joblib.load("models/rf_model.pkl")
feat_cols = joblib.load("models/feature_columns.pkl")
feature_means = joblib.load("models/feature_means.pkl")

# ------------------------------
# Page config
# ------------------------------
st.set_page_config(page_title="Injury Risk Predictor", layout="centered")

st.title("Athlete Injury Risk Prediction System")
st.markdown("###  Data-driven workload & wellness monitoring")
st.write("Provide daily condition and workload inputs to estimate injury risk.")

st.divider()

# ------------------------------
# INPUT SECTION (PROFESSIONAL + FRIENDLY)
# ------------------------------
st.subheader(" Player Monitoring Inputs")

col1, col2 = st.columns(2)

with col1:
    readiness = st.slider(
        "How prepared do you feel for training today? (Readiness)",
        1, 10, 7,
        help="1 = Very low readiness, 10 = Fully prepared"
    )

    fatigue = st.slider(
        "How tired are you feeling right now? (Fatigue)",
        1, 10, 5,
        help="1 = Fully fresh, 10 = Extremely fatigued"
    )

    soreness = st.slider(
        "How would you rate your soreness on a scale of 1 to 10? (Soreness)",
        1, 10, 5,
        help="1 = No soreness, 10 = Severe soreness"
    )

with col2:
    sleep_duration = st.slider(
        "Sleep duration in the last 24h (Sleep Duration)",
        0.0, 12.0, 7.0,
        help="Recommended: 7–9 hours"
    )

    acwr = st.slider(
        "How heavy has your recent training been compared to usual? (ACWR)",
        0.0, 3.0, 1.0,
        help="Represents acute:chronic workload ratio"
    )

    recent_injury = st.checkbox(
        "Have you experienced a recent injury? (last 4 weeks)"
    )

st.divider()

# ------------------------------
# PREDICTION
# ------------------------------
if st.button("Predict Injury Risk"):

    # Base input
    input_data = pd.DataFrame([feature_means])

    # Replace user inputs
    input_data["readiness"] = readiness
    input_data["fatigue"] = fatigue
    input_data["soreness"] = soreness
    input_data["sleep_duration"] = sleep_duration
    input_data["acwr"] = acwr
    input_data["recent_injury"] = int(recent_injury)

    input_data = input_data[feat_cols]

    # ------------------------------
    #  MODEL PREDICTION
    # ------------------------------
    model_prob = model.predict_proba(input_data)[0][1]

    # ------------------------------
    #  RULE-BASED LOGIC
    # ------------------------------
    rule_score = 0

    # Negative factors
    if fatigue >= 7:
        rule_score += 2
    if soreness >= 7:
        rule_score += 2
    if acwr > 1.3:
        rule_score += 2
    if sleep_duration < 6:
        rule_score += 1
    if recent_injury:
        rule_score += 3

    # Positive factors
    if readiness >= 8:
        rule_score -= 2
    if fatigue <= 3:
        rule_score -= 1
    if soreness <= 3:
        rule_score -= 1

    # Final probability adjustment
    adjusted_prob = model_prob + (rule_score * 0.03)
    prob = max(0, min(1, adjusted_prob))

    # ------------------------------
    # OUTPUT
    # ------------------------------
    st.subheader(f"Injury Risk Probability: {prob:.2%}")

    if prob < 0.05:
        st.success("🟢 Low Risk")
        risk_level = "Low"
    elif prob < 0.15:
        st.warning("🟡 Moderate Risk")
        risk_level = "Moderate"
    else:
        st.error("🔴 High Risk")
        risk_level = "High"

    st.divider()

    # ------------------------------
    # EXPLANATION
    # ------------------------------
    st.subheader(" Key Risk Indicators")

    reasons = []

    if acwr > 1.3:
        reasons.append("⚠️ Elevated workload (ACWR)")
    if sleep_duration < 6:
        reasons.append("😴 Insufficient sleep duration")
    if fatigue > 6:
        reasons.append("💤 High fatigue levels")
    if soreness > 6:
        reasons.append("🦵 Elevated muscle soreness")
    if readiness < 5:
        reasons.append("⚡ Low readiness score")
    if recent_injury:
        reasons.append("🩹 Recent injury history")

    if len(reasons) == 0:
        st.write("✅ No significant risk indicators detected.")
    else:
        for r in reasons:
            st.write(r)

    st.divider()

    # ------------------------------
    # GRAPH
    # ------------------------------
    st.subheader("Player Condition Overview")

    metrics = {
        "Readiness": readiness,
        "Fatigue": fatigue,
        "Soreness": soreness,
        "Sleep": sleep_duration,
        "ACWR": acwr
    }

    fig, ax = plt.subplots()
    ax.bar(metrics.keys(), metrics.values())
    ax.set_title("Current Player Condition Metrics")

    st.pyplot(fig)

    # ------------------------------
    # RISK GAUGE
    # ------------------------------
    st.subheader("🎯 Risk Level Indicator")

    st.progress(float(prob))

    if risk_level == "High":
        st.write("⚠️ High injury risk: Immediate load management and recovery recommended.")
    elif risk_level == "Moderate":
        st.write("⚠️ Moderate risk: Monitor workload and recovery closely.")
    else:
        st.write("✅ Low risk: Athlete condition appears stable.")

    st.divider()

