import streamlit as st
import pandas as pd

st.title("Coffee Market Intelligence ☕")

# Load data
price_df = pd.read_csv("data/coffee_prices.csv")
weather_df = pd.read_csv("data/weather.csv", names=["time", "temp", "humidity"])

# Price chart
st.subheader("Coffee Price")
st.line_chart(price_df["Close"])

# Weather chart
st.subheader("Brazil Weather (Minas Gerais)")
st.line_chart(weather_df["temp"])

# Simple signal
latest_temp = weather_df["temp"].iloc[-1]

if latest_temp > 300:
    st.metric("Weather Risk", "HIGH")
else:
    st.metric("Weather Risk", "LOW")