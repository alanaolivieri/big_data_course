"""Ejecutar con python -m streamlit run apps/app_streamlit.py desde la carpeta de notebooks PySpark."""

import streamlit as st

# Solo para que funcione en el despliegue de Streamlit Cloud
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
# Hasta aquí, si se usa solo local estas 4 líneas las comentamos

from apps.panel_siniestros import cargar_datos, distritos, figura_panel

st.set_page_config(page_title='Panel de siniestros', layout='wide')
st.title('Siniestros de tráfico en Barcelona')

datos = cargar_datos()

distrito = st.sidebar.selectbox('Distrito', distritos(datos))
periodo = st.sidebar.slider('Mes inicial y final', 1, 12, (1, 12))
st.plotly_chart(figura_panel(datos, distrito, periodo))
st.caption('Los recuentos describen expedientes registrados. Para comparar riesgo hace falta medir la exposición al tráfico.')
