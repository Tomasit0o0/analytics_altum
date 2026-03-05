import streamlit as st
import sympy as sp
import numpy as np
import plotly.graph_objects as go

def mostrar_interfaz():
    st.title("📈 Optimizador Visual con Cálculo")
    st.markdown("---")
    st.write("Encuentra los puntos críticos de una función, clasifícalos y visualiza la **recta tangente** con pendiente cero.")

    funcion_str = st.text_input("Ingresa tu función f(x):", value="x**3 - 6*x**2 + 9*x + 1")
    
    if st.button("Calcular y Graficar"):
        try:
            x = sp.Symbol('x')
            funcion_str = funcion_str.replace('^', '**')
            f = sp.sympify(funcion_str)
            
            # 1. Primera y segunda derivada
            f_prima = sp.diff(f, x)
            f_doble_prima = sp.diff(f_prima, x)
            puntos_criticos = sp.solve(f_prima, x)
            
            # 2. Mostrar fórmulas
            st.subheader("Resultados Matemáticos:")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.latex(f"f(x) = {sp.latex(f)}")
            with col2:
                st.latex(f"f'(x) = {sp.latex(f_prima)}")
            with col3:
                st.latex(f"f''(x) = {sp.latex(f_doble_prima)}")
                
            # 3. Preparar datos de la curva original
            f_numerica = sp.lambdify(x, f, "numpy")
            x_vals = np.linspace(-2, 6, 400)
            y_vals = f_numerica(x_vals)
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x_vals, y=y_vals, mode='lines', name='f(x)', line=dict(color='#1f77b4', width=3)))
            
            st.subheader("Análisis de Optimización:")
            
            # 4. Evaluar puntos críticos y dibujar tangentes
            for pc in puntos_criticos:
                if pc.is_real:
                    pc_float = float(pc.evalf())
                    y_pc = f_numerica(pc_float)
                    
                    eval_2da_derivada = float(f_doble_prima.subs(x, pc_float).evalf())
                    
                    if eval_2da_derivada > 0:
                        tipo_punto = "Mínimo"
                        color_punto = "#00cc96" 
                    elif eval_2da_derivada < 0:
                        tipo_punto = "Máximo"
                        color_punto = "#ef553b" 
                    else:
                        tipo_punto = "Punto de Inflexión"
                        color_punto = "#ffa15a" 
                        
                    st.write(f"🔹 En **x = {pc_float:.2f}**, es un **{tipo_punto}** (f''(x) = {eval_2da_derivada:.2f}). La pendiente de la recta tangente es exactamente 0.")

                    # DIBUJAR LA RECTA TANGENTE HORIZONTAL
                    # Creamos una línea que va de x-1.5 a x+1.5, manteniéndose en la misma altura (y_pc)
                    x_tangente = [pc_float - 1.5, pc_float + 1.5]
                    y_tangente = [y_pc, y_pc]
                    
                    fig.add_trace(go.Scatter(
                        x=x_tangente, y=y_tangente, 
                        mode='lines', 
                        name=f'Tangente (m=0)',
                        line=dict(color=color_punto, width=2, dash='dash') # Línea punteada del mismo color del punto
                    ))

                    # DIBUJAR EL PUNTO CRÍTICO
                    fig.add_trace(go.Scatter(
                        x=[pc_float], y=[y_pc], 
                        mode='markers', 
                        name=f'{tipo_punto}',
                        marker=dict(color=color_punto, size=14, symbol='circle', line=dict(color='white', width=2))
                    ))
            
            st.plotly_chart(fig, use_container_width=True)
            
        except Exception as e:
            st.error(f"Error matemático. Revisa la sintaxis de tu función. Detalle: {e}")