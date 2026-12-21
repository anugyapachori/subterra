import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import time
from datetime import datetime

st.set_page_config(page_title="SUBTERRA", page_icon="??", layout="wide")

st.title("SUBTERRA")
st.caption("Extraterrestrial Agriculture Monitoring and Simulation Platform")

st.sidebar.title("SUBTERRA")
page = st.sidebar.radio("Navigation", ["Mission Control", "Soil Monitoring", "Environment Simulator", "Mycorrhizal System", "Event Simulation", "Data Analytics"])

if "history" not in st.session_state:
    st.session_state.history = []

if page == "Mission Control":
    st.header("Mission Control Center")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Temperature", "24 øC")
    col2.metric("Soil Moisture", "42 % ")
    col3.metric("Soil pH", "6.5")
    col4.metric("Nutrient Index", "82 % ")
    st.subheader("System Overview")
    st.info("SUBTERRA monitoring system initialized.")

elif page == "Soil Monitoring":
    st.header("Soil Monitoring")
    temperature = st.slider("Temperature øC", -50, 100, 24)
    moisture = st.slider("Soil Moisture %%", 0, 100, 42)
    ph = st.slider("Soil pH", 0.0, 14.0, 6.5)
    if st.button("Record Reading"):
        st.session_state.history.append({"Time": datetime.now(), "Temperature": temperature, "Moisture": moisture, "pH": ph})
        st.success("Reading recorded!")

elif page == "Environment Simulator":
    st.header("Environment Simulator")
    environment = st.selectbox("Select Environment", ["Earth Habitat", "Lunar Environment", "Martian Environment"])
    st.write("Selected environment:", environment)
    st.info("This module will simulate environmental conditions inside a protected growth chamber.")

elif page == "Mycorrhizal System":
    st.header("Mycorrhizal Soil System")
    st.write("Conceptual interaction between plant roots, fungal networks and porous nutrient matrix.")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=[0,1,2,3,4], y=[1,3,2,4,2], mode="lines+markers", name="Fungal Network"))
    fig.add_trace(go.Scatter(x=[2,2,2,2], y=[0,1,2,3], mode="lines+markers", name="Plant Root"))
    fig.update_layout(template="plotly_dark", title="Root-Fungal Network")
    st.plotly_chart(fig, use_container_width=True)

elif page == "Event Simulation":
    st.header("Environmental Event Simulation")
    event = st.selectbox("Select Event", ["Normal", "Moisture Deficit", "Temperature Stress", "Nutrient Deficiency"])
    duration = st.slider("Simulation Steps", 5, 50, 20)
    if st.button("Run Simulation"):
        values = np.cumsum(np.random.randn(duration))
        fig = px.line(x=list(range(duration)), y=values, title=event, template="plotly_dark")
        st.plotly_chart(fig, use_container_width=True)

elif page == "Data Analytics":
    st.header("Research Data Analytics")
    if st.session_state.history:
        df = pd.DataFrame(st.session_state.history)
        st.dataframe(df, use_container_width=True)
        st.download_button("Download CSV", df.to_csv(index=False), "subterra_data.csv")
    else:
        st.info("No readings recorded yet.")

st.divider()
st.caption("SUBTERRA | Research Prototype | Simulated readings")
