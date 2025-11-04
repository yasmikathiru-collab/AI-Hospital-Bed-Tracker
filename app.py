import streamlit as st
import time
import pandas as pd

from modules.data_generator import update_bed_data, get_current_data
from modules.analytics import occupancy_forecast
from modules.visualizer import plot_availability, plot_occupancy_pie

st.set_page_config(page_title="🏥 Real-Time Hospital Bed Tracker", layout="wide")
st.title("🏥 Real-Time Hospital Bed Occupancy Tracker")
st.markdown("""
Monitor and analyze hospital bed usage in real-time using live data simulation and analytics.
""")

refresh_rate = st.slider("⏱ Refresh interval (seconds):", 5, 60, 10)
placeholder = st.empty()

while True:
    df = update_bed_data()
    current_data = get_current_data()
    
    avg_occ, pred_next = occupancy_forecast(current_data)
    
    with placeholder.container():
        st.subheader("📋 Current Bed Availability Data")
        st.dataframe(current_data, use_container_width=True)

        col1, col2 = st.columns(2)
        with col1:
            st.plotly_chart(plot_availability(current_data), use_container_width=True)
        with col2:
            st.plotly_chart(plot_occupancy_pie(current_data), use_container_width=True)

        st.markdown("---")
        st.metric("🔸 Average Occupancy (%)", f"{avg_occ:.2f}%")
        st.metric("🔮 Predicted Next Occupancy (%)", f"{pred_next:.2f}%")

        # ⚠️ Alert section for low availability
        low_avail = current_data[current_data["Available Beds"] < 5]
        if not low_avail.empty:
            st.error(f"⚠️ Low Availability in: {', '.join(low_avail['Department'].tolist())}")

    time.sleep(refresh_rate)
