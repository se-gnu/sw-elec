import pandas as pd
import streamlit as st

st.title("GreenDrone")
df = pd.read_csv("flights.csv")
st.dataframe(df)
