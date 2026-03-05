import streamlit as st
from modulos import calculo
from modulos import datos
from modulos import estadistica # Importamos el nuevo módulo

st.set_page_config(page_title="Analytics Altum", page_icon="🚀", layout="wide")

st.sidebar.title("⚙️ Navegación")
modulo_seleccionado = st.sidebar.radio(
    "Selecciona un módulo:",
    ["🏠 Inicio", "📈 Cálculo y Optimización", "📊 Datos Reales", "📉 Análisis Estadístico"] # Nueva opción aquí
)

if modulo_seleccionado == "🏠 Inicio":
    st.title("🚀 Bienvenido a Analytics Altum")
    st.markdown("---")
    st.write("Esta es tu plataforma central para herramientas de análisis de datos e ingeniería.")

elif modulo_seleccionado == "📈 Cálculo y Optimización":
    calculo.mostrar_interfaz()

elif modulo_seleccionado == "📊 Datos Reales":
    datos.mostrar_interfaz()

elif modulo_seleccionado == "📉 Análisis Estadístico":
    # Llamamos a la nueva interfaz
    estadistica.mostrar_interfaz()