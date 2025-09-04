import streamlit as st
import pandas as pd

EXCEL_PATH = "odisha_diseases_39_with_updated_treatments.xlsx"

df = pd.read_excel(EXCEL_PATH)
st.write(df)
