import streamlit as st

st.set_page_config(layout="wide")

st.title("TruthShield Layout Test")

left, right = st.columns(2)

with left:
    st.success("LEFT COLUMN TEST")

with right:
    st.success("RIGHT COLUMN TEST")