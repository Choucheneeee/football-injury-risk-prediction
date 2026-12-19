import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(
    page_title="Athlete Injury Risk Prediction System",
    page_icon="🏃",
    layout="centered"
)

MODELS_DIR = "models" if os.path.exists("models") else "../models"

@st.cache_resource
def load_models():
    model = joblib.load(os.path.join(MODELS_DIR, "injury_model_simple.pkl"))
    features = joblib.load(os.path.join(MODELS_DIR, "feature_columns_simple.pkl"))
    return model, features

model, features = load_models()

# ---------- HEADER ----------
st.title("Athlete Injury Risk Prediction System")
st.caption("Data-driven workload & wellness monitoring")
st.markdown("Provide daily condition and workload inputs to estimate injury risk.")
st.divider()

# ---------- INPUTS ----------
st.subheader("Player Monitoring Inputs")

col1, col2 = st.columns(2)

with col1:
    readiness = st.slider(
        "How prepared do you feel for training today? (Readiness)",
        min_value=1, max_value=10, value=5,
        key="readiness_slider"
    )
    fatigue = st.slider(
        "How tired are you feeling right now? (Fatigue)",
        min_value=1, max_value=10, value=7,
        key="fatigue_slider"
    )
    soreness = st.slider(
        "How would you rate your soreness on a scale of 1 to 10? (Soreness)",
        min_value=1, max_value=10, value=8,
        key="soreness_slider"
    )

with col2:
    sleep = st.slider(
        "Sleep duration in the last 24h (Sleep Duration)",
        min_value=0.0, max_value=12.0, value=6.6, step=0.1,
        key="sleep_slider"
    )
    acwr = st.slider(
        "How heavy has your recent training been compared to usual? (ACWR)",
        min_value=0.0, max_value=3.0, value=2.13, step=0.01,
        key="acwr_slider"
    )
    recent_injury = st.checkbox(
        "Have you experienced a recent injury? (last 4 weeks)",
        key="recent_injury_checkbox"
    )

# ---------- PREDICTION ----------
input_df = pd.DataFrame(
    [[readiness, fatigue, soreness, sleep, acwr, int(recent_injury)]],
    columns=features
)
prob = model.predict_proba(input_df)[0, 1]
risk_pct = prob * 100

# ---------- KEY RISK INDICATORS (calculés AVANT l'affichage du niveau) ----------
indicators = []
if acwr > 1.5:
    indicators.append("⚠️ Elevated workload (ACWR)")
if fatigue >= 7:
    indicators.append("💤 High fatigue levels")
if soreness >= 7:
    indicators.append("🦵 Elevated muscle soreness")
if sleep < 7:
    indicators.append("😴 Insufficient sleep duration")
if recent_injury:
    indicators.append("🩹 Recent injury history")

n_indicators = len(indicators)

# ---------- DÉCISION FINALE (modèle OU indicateurs) ----------
# Un athlète avec 3+ indicateurs rouges est à risque, même si le modèle
# donne une probabilité basse (ce qui arrive souvent avec les modèles
# entraînés sur des données très déséquilibrées).
high_risk = (risk_pct >= 15) or (n_indicators >= 3)

if high_risk:
    risk_level = "High Risk"
    risk_emoji = "🔴"
else:
    risk_level = "Low Risk"
    risk_emoji = "🟢"

# ---------- AFFICHAGE PROBABILITÉ + NIVEAU ----------
st.divider()

col_out1, col_out2 = st.columns([3, 1])
with col_out1:
    st.markdown(f"#### Injury Risk Probability: {risk_pct:.2f}%")
with col_out2:
    st.markdown(f"### {risk_emoji} **{risk_level}**")

# ---------- KEY RISK INDICATORS ----------
st.subheader("Key Risk Indicators")

if indicators:
    for ind in indicators:
        st.markdown(f"- {ind}")
else:
    st.markdown("✅ No major risk indicators detected")

st.divider()

# ---------- PLAYER CONDITION OVERVIEW ----------
st.subheader("Player Condition Overview")

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Readiness", f"{readiness}/10")
c2.metric("Fatigue", f"{fatigue}/10")
c3.metric("Soreness", f"{soreness}/10")
c4.metric("Sleep", f"{sleep:.1f}h")
c5.metric("ACWR", f"{acwr:.2f}")

st.divider()

# ---------- RISK LEVEL INDICATOR ----------
st.subheader("🎯 Risk Level Indicator")

if high_risk:
    st.error("⚠️ High injury risk: Immediate load management and recovery recommended.")
else:
    st.success("✅ Low injury risk: Continue current training program.")