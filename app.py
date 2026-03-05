import streamlit as st
from modulos import calculo, datos, estadistica

# Configuración básica de la página
st.set_page_config(page_title="Analytics Altum", page_icon="🚀", layout="wide")

# Menú de navegación
st.sidebar.title("⚙️ Navegación")
modulo_seleccionado = st.sidebar.radio(
    "Selecciona un módulo:",
    ["🏠 Inicio", "📈 Cálculo y Optimización", "📊 Datos Reales", "📉 Análisis Estadístico"]
)

# --- PANTALLA DE INICIO (LANDING PAGE) ---
if modulo_seleccionado == "🏠 Inicio":
    st.title("🚀 Bienvenido a Analytics Altum")
    st.markdown("---")
    st.write("Una plataforma analítica interactiva diseñada para transformar matemáticas complejas y datos crudos en decisiones visuales y claras.")
    
    st.markdown("### 🛠️ Herramientas Disponibles")
    st.write("Utiliza el menú lateral de la izquierda para navegar entre nuestros tres motores de análisis:")
    
    # Creamos 3 columnas para que parezcan "tarjetas" de presentación
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("**📈 Cálculo y Optimización**")
        st.write("Encuentra máximos y mínimos locales de funciones matemáticas puras utilizando derivadas, cálculo simbólico y rectas tangentes.")
        
    with col2:
        st.success("**📊 Datos Reales**")
        st.write("Ajusta curvas polinomiales a conjuntos de datos experimentales y encuentra puntos óptimos en escenarios impredecibles del mundo real.")
        
    with col3:
        st.warning("**📉 Análisis Estadístico**")
        st.write("Calcula métricas descriptivas, visualiza histogramas interactivos y superpón campanas de Gauss para entender la distribución de tus variables.")
        
    st.markdown("---")
    
    # Sección de Tecnologías (Excelente para un portafolio)
    st.markdown("### 💻 Tecnologías Utilizadas")
    st.write("Este motor analítico está construido 100% en Python, integrando las mejores librerías del ecosistema de Ciencia de Datos e Ingeniería:")
    
    # Usamos columnas pequeñas para hacer etiquetas visuales
    t1, t2, t3, t4, t5, t6 = st.columns(6)
    t1.button("🐍 Python 3")
    t2.button("👑 Streamlit")
    t3.button("🐼 Pandas")
    t4.button("🧮 SymPy")
    t5.button("🔬 SciPy")
    t6.button("📊 Plotly")

# --- LLAMADA A LOS MÓDULOS ---
elif modulo_seleccionado == "📈 Cálculo y Optimización":
    calculo.mostrar_interfaz()

elif modulo_seleccionado == "📊 Datos Reales":
    datos.mostrar_interfaz()

elif modulo_seleccionado == "📉 Análisis Estadístico":
    estadistica.mostrar_interfaz()