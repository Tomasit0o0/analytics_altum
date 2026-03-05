import streamlit as st
from modulos import calculo
from modulos import datos # Importamos nuestro nuevo módulo

st.set_page_config(page_title="Analytics Altum", page_icon="🚀", layout="wide")

st.sidebar.title("⚙️ Navegación")
modulo_seleccionado = st.sidebar.radio(
    "Selecciona un módulo:",
    ["🏠 Inicio", "📈 Cálculo y Optimización", "📊 Datos Reales"] # Agregamos la nueva opción
)

if modulo_seleccionado == "🏠 Inicio":
    st.title("🚀 Bienvenido a Analytics Altum")
    st.markdown("---")
    st.write("Esta es tu plataforma central para herramientas de análisis de datos e ingeniería.")

elif modulo_seleccionado == "📈 Cálculo y Optimización":
    calculo.mostrar_interfaz()

elif modulo_seleccionado == "📊 Datos Reales":
    # Llamamos a la interfaz que acabamos de crear
    datos.mostrar_interfaz()