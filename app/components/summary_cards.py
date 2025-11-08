import streamlit as st
import pandas as pd

def metric_card(title, value, delta=None, color="white"):
    """Reusable metric card with clean UI"""
    st.markdown(
        f"""
        <div style="
            background-color: #111;
            border-radius: 15px;
            padding: 1.5rem;
            text-align: center;
            box-shadow: 0 0 15px rgba(255,255,255,0.1);
            color: {color};
            font-family: 'Poppins', sans-serif;">
            <h4 style="margin-bottom: 0.5rem;">{title}</h4>
            <h2 style="margin-top: 0;">{value}</h2>
            {f'<p style="color: #999;">{delta}</p>' if delta else ''}
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_summary_cards(df: pd.DataFrame):
    """Display summary metrics and overall telemetry insights"""
    st.subheader("📊 Session Summary Insights")

    # Compute base stats
    avg_speed = df["Speed_mean"].mean() if "Speed_mean" in df.columns else None
    avg_rpm = df["RPM_mean"].mean() if "RPM_mean" in df.columns else None
    avg_throttle = df["Throttle_mean"].mean() if "Throttle_mean" in df.columns else None
    avg_brake = df["Brake_mean"].mean() if "Brake_mean" in df.columns else None

    # Health-based stats
    total_laps = len(df)
    healthy_laps = (df["PredictedHealth"] == "Healthy").sum() if "PredictedHealth" in df.columns else 0
    failure_laps = total_laps - healthy_laps
    failure_risk = (failure_laps / total_laps) * 100 if total_laps > 0 else 0

    # Display in rows
    col1, col2, col3 = st.columns(3)
    with col1:
        metric_card("🏁 Avg Speed", f"{avg_speed:.1f} km/h" if avg_speed else "N/A")
    with col2:
        metric_card("🔥 Avg RPM", f"{avg_rpm:,.0f}" if avg_rpm else "N/A")
    with col3:
        metric_card("⚙️ Avg Throttle", f"{avg_throttle:.1f}%" if avg_throttle else "N/A")

    col4, col5, col6 = st.columns(3)
    with col4:
        metric_card("🛑 Avg Brake", f"{avg_brake:.1f}%" if avg_brake else "N/A")
    with col5:
        metric_card("💀 Failure Risk", f"{failure_risk:.1f}%")
    with col6:
        metric_card("✅ Healthy Laps", f"{healthy_laps}/{total_laps}")

    # Optional Health Distribution Chart
    if "PredictedHealth" in df.columns:
        st.markdown("### 🧩 Health Distribution")
        health_counts = df["PredictedHealth"].value_counts().reset_index()
        health_counts.columns = ["HealthStatus", "Count"]  # ✅ Fix column name issue
        st.bar_chart(health_counts.set_index("HealthStatus"))
