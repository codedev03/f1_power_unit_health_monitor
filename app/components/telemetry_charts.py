# app/components/telemetry_charts.py
import streamlit as st
import plotly.express as px

def show_telemetry_charts(df):
    """Displays telemetry trends (Speed, RPM, Throttle, Brake)"""
    
    st.subheader("📊 Telemetry Metrics")

    telemetry_columns = [
        ("Speed_mean", "Average Speed (km/h)"),
        ("Throttle_mean", "Throttle (%)"),
        ("Brake_mean", "Brake Pressure (%)"),
        ("RPM_mean", "Engine RPM"),
        ("EngineTemp_mean", "Engine Temperature (°C)"),
        ("OilTemp_mean", "Oil Temperature (°C)"),
        ("FuelFlow_mean", "Fuel Flow (g/s)"),
        ("ERS_Deploy_kJ", "ERS Deployment (kJ)"),
    ]

    
    for col, label in telemetry_columns:
        if col in df.columns:
            fig = px.line(
                df,
                x="LapNumber",
                y=col,
                title=f"{label} per Lap",
                markers=True,
                color_discrete_sequence=["#00b4d8"]
            )
            fig.update_layout(
                xaxis_title="Lap Number",
                yaxis_title=label,
                template="plotly_white",
                height=400
            )
            st.plotly_chart(fig, use_container_width=True)
