import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

def mostrar_interfaz():
    st.title("📊 Optimización con Datos Reales")
    st.markdown("---")
    st.write("Sube tus datos (o usa los de prueba) y encontraremos la curva matemática que mejor se ajusta para hallar su punto óptimo.")

    # 1. Elegir la fuente de datos
    fuente_datos = st.radio("Elige la fuente de tus datos:", ["Usar datos de prueba", "Subir mi propio archivo CSV"])

    if fuente_datos == "Usar datos de prueba":
        # Generamos datos simulados de "Costos de Producción" en una fábrica
        np.random.seed(42)
        unidades = np.linspace(10, 100, 30)
        # Creamos una curva en forma de U y le añadimos "ruido" (desorden del mundo real)
        costos = 0.5 * (unidades - 55)**2 + 200 + np.random.normal(0, 150, 30)
        df = pd.DataFrame({'Unidades Producidas': unidades, 'Costo de Producción ($)': costos})
    else:
        archivo = st.file_uploader("Sube un archivo CSV con dos columnas numéricas", type=["csv"])
        if archivo is not None:
            df = pd.read_csv(archivo)
        else:
            st.info("👆 Por favor sube un archivo CSV para continuar.")
            return

    # 2. Mostrar la tabla de datos
    st.write("Vista previa de tus datos:")
    st.dataframe(df.head())

    col_x = df.columns[0]
    col_y = df.columns[1]
    x_vals = df[col_x].values
    y_vals = df[col_y].values

    # 3. Ciencia de Datos: Ajuste de Curva (Regresión Polinomial)
    st.subheader("Ajuste Matemático y Optimización")
    grado = st.slider("Selecciona la flexibilidad de la curva (Grado del polinomio):", 1, 4, 2)
    
    # np.polyfit encuentra la ecuación matemática que pasa más cerca de todos los puntos
    coeficientes = np.polyfit(x_vals, y_vals, grado)
    polinomio = np.poly1d(coeficientes) # Esta es nuestra nueva f(x)

    # 4. Cálculo: Derivada para encontrar el punto óptimo
    derivada = np.polyder(polinomio) # f'(x)
    raices = np.roots(derivada)      # Igualamos a 0

    # Filtramos para quedarnos solo con los puntos que están dentro de nuestra gráfica
    puntos_criticos = [r.real for r in raices if np.isreal(r) and min(x_vals) <= r.real <= max(x_vals)]

    # 5. Generar la gráfica
    x_line = np.linspace(min(x_vals), max(x_vals), 100)
    y_line = polinomio(x_line)

    fig = go.Figure()
    
    # Dibujar los datos reales (los puntos desordenados)
    fig.add_trace(go.Scatter(x=x_vals, y=y_vals, mode='markers', name='Datos Reales', marker=dict(color='gray', opacity=0.7)))
    
    # Dibujar la curva matemática perfecta
    fig.add_trace(go.Scatter(x=x_line, y=y_line, mode='lines', name=f'Curva Matemática (Grado {grado})', line=dict(color='#1f77b4', width=3)))

    # Dibujar el punto óptimo encontrado con cálculo
    for pc in puntos_criticos:
        y_pc = polinomio(pc)
        fig.add_trace(go.Scatter(
            x=[pc], y=[y_pc], 
            mode='markers', 
            name=f'Punto Óptimo (x={pc:.1f})', 
            marker=dict(color='red', size=15, symbol='star', line=dict(color='black', width=1))
        ))

    fig.update_layout(xaxis_title=col_x, yaxis_title=col_y)
    st.plotly_chart(fig, use_container_width=True)
    
    if puntos_criticos:
        st.success(f"✅ El cálculo sugiere que el punto óptimo en la vida real está cerca de **{puntos_criticos[0]:.1f} {col_x}**.")