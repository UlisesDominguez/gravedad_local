import streamlit as st
import pandas as pd
import numpy as np

# Calculo
def calcular_gravedad(latitud, altitud):
    phi = np.radians(latitud)
    g = 9.780327 * (1 + 0.0053024 * np.sin(phi)**2 - 0.0000058 * np.sin(2*phi)**2)
    g -= 3.086e-6 * altitud
    return g

st.title("Cálculo de Gravedad Local")

uploaded_file = st.file_uploader("Sube tu archivo CSV", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    df['gravedad'] = df.apply(lambda row: calcular_gravedad(row['latitud'], row['altitud']), axis=1)
    st.dataframe(df)
