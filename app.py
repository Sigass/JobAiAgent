import streamlit as st
import pandas as pd
from main import run

st.title("🚀 Job AI Agent")

if st.button("Run"):

    data = run()

    df = pd.DataFrame(data)

    st.dataframe(df)