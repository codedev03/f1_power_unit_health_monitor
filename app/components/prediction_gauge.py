# app/components/prediction_gauge.py
import streamlit as st
import plotly.graph_objects as go

def show_health_gauge(score):
    st.subheader("🧭 Predicted Health Gauge")

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        gauge={'axis': {'range': [0, 100]},
               'bar': {'color': "limegreen" if score > 70 else "orange" if score > 40 else "red"},
               'steps': [
                   {'range': [0, 40], 'color': "rgba(255,0,0,0.2)"},
                   {'range': [40, 70], 'color': "rgba(255,165,0,0.2)"},
                   {'range': [70, 100], 'color': "rgba(0,255,0,0.2)"}],
              },
        title={'text': "Overall Power Unit Health"}))
    st.plotly_chart(fig, use_container_width=True)
