# app/streamlit_app.py
import sys
import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

from components.telemetry_charts import show_telemetry_charts
from components.prediction_gauge import show_health_gauge
from components.summary_cards import show_summary_cards
from utils.preprocess import align_features

st.set_page_config(page_title="F1 Power Unit Health Dashboard", layout="wide")

st.title("🏎️ F1 Power Unit Health Dashboard")

# Upload telemetry CSV
uploaded = st.file_uploader("📂 Upload processed telemetry CSV", type="csv")

if uploaded:
    # Load CSV
    df = pd.read_csv(uploaded)
    st.success("✅ File uploaded successfully!")

    # Load model
    model = joblib.load("models/pu_health_model.pkl")

    # Align features before prediction
    try:
        X = align_features(df.drop(columns=["LapNumber"], errors="ignore"), model)
    except Exception as e:
        st.error(f"Feature alignment error: {e}")
        st.stop()

    # Predict
    df["PredictedHealth"] = model.predict(X)

    # Tabs for visualization
    tab1, tab2, tab3 = st.tabs(["📈 Telemetry", "⚙️ Predictions", "📊 Summary"])

    with tab1:
        show_telemetry_charts(df)
        st.subheader("📉 Telemetry Correlation Matrix")
        numeric_df = df.select_dtypes("number")
        corr = numeric_df.corr().fillna(0)
        fig = px.imshow(corr, text_auto=True, title="Telemetry Parameter Correlation")
        st.plotly_chart(fig, use_container_width=True)


    with tab2:
        st.subheader("Power Unit Health Predictions")
        fig = px.scatter(
            df,
            x="LapNumber",
            y="Speed_mean" if "Speed_mean" in df.columns else df.columns[0],
            color="PredictedHealth",
            color_discrete_map={"Healthy": "green", "PotentialFailure": "red"},
            title="Predicted Power Unit Health per Lap",
        )
        st.plotly_chart(fig, use_container_width=True)

        # Compute overall health score (percentage of healthy laps)
        health_score = (df["PredictedHealth"] == "Healthy").mean() * 100
        show_health_gauge(health_score)

    with tab3:
        show_summary_cards(df)

else:
    st.info("👆 Upload a processed telemetry CSV file to begin analysis.")
