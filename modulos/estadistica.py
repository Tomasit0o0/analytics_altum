import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import scipy.stats as stats

def mostrar_interfaz():
    st.title("📉 Análisis Estadístico")
    st.markdown("---")
    st.write("Analiza la distribución de tus datos, calcula métricas clave y visualiza la Campana de Gauss (Distribución Normal).")

    # 1. Fuente de datos
    fuente = st.radio("Elige la fuente de datos:", ["Usar datos de prueba (Notas de estudiantes)", "Subir mi propio CSV"])
    
    if fuente == "Usar datos de prueba (Notas de estudiantes)":
        # Simulamos las notas de 200 estudiantes (promedio 3.5, desviación 0.8)
        np.random.seed(42)
        datos = np.random.normal(loc=3.5, scale=0.8, size=200)
        datos = np.clip(datos, 0.0, 5.0) # Aseguramos que las notas estén entre 0 y 5
        df = pd.DataFrame({'Notas Finales': datos})
    else:
        archivo = st.file_uploader("Sube un CSV con una columna numérica", type=["csv"])
        if archivo:
            df = pd.read_csv(archivo)
        else:
            st.info("👆 Sube un archivo para comenzar el análisis.")
            return

    # 2. Extraer los datos y calcular métricas
    col_name = df.columns[0]
    data_vals = df[col_name].dropna().values

    media = np.mean(data_vals)
    mediana = np.median(data_vals)
    desviacion = np.std(data_vals)

    # 3. Mostrar las métricas en tarjetas visuales (UI de Streamlit)
    st.subheader("Métricas Descriptivas")
    col1, col2, col3 = st.columns(3)
    col1.metric("Media (Promedio)", f"{media:.2f}")
    col2.metric("Mediana", f"{mediana:.2f}")
    col3.metric("Desviación Estándar", f"{desviacion:.2f}")

    # 4. Crear el Histograma y la Campana de Gauss
    st.subheader("Distribución de los Datos")
    fig = go.Figure()
    
    # El Histograma (las barras)
    fig.add_trace(go.Histogram(
        x=data_vals, 
        histnorm='probability density', 
        name='Frecuencia de Datos', 
        marker_color='#636EFA', 
        opacity=0.7
    ))

    # La Campana de Gauss (la línea curva)
    x_rango = np.linspace(min(data_vals), max(data_vals), 100)
    y_campana = stats.norm.pdf(x_rango, media, desviacion)
    
    fig.add_trace(go.Scatter(
        x=x_rango, 
        y=y_campana, 
        mode='lines', 
        name='Distribución Normal', 
        line=dict(color='#EF553B', width=3)
    ))

    fig.update_layout(xaxis_title=col_name, yaxis_title="Densidad / Frecuencia")
    st.plotly_chart(fig, use_container_width=True)
    
    # 5. Conclusión automática
    st.success(f"💡 **Análisis rápido:** El promedio de '{col_name}' es {media:.2f}. Una desviación estándar de {desviacion:.2f} indica qué tan dispersos están los datos alrededor de ese promedio.")