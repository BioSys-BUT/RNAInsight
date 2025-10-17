import streamlit as st, base64

def sidebar_logo():
    with open("data/BioSys_BUT_logo.png", "rb") as f:
        encoded = base64.b64encode(f.read()).decode()
    st.sidebar.markdown(f"""
    <p align="center">
      <a href="https://www.ubmi.fekt.vut.cz/skupina-bioinformatiky-systemove-biologie-biosysbut" target="_blank">
        <img src="data:image/png;base64,{encoded}" width="180">
      </a>
    </p>
    """, unsafe_allow_html=True)
