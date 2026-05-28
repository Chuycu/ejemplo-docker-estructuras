import streamlit as st
import time
from database import OrderDatabase
from models import ColaOrdenes

# Inicializar objetos
if 'db' not in st.session_state:
    st.session_state.db = OrderDatabase()
if 'cola' not in st.session_state:
    st.session_state.cola = ColaOrdenes(st.session_state.db)

st.title(" Sistema de Procesamiento de Órdenes")

# Sidebar - Agregar Orden
st.sidebar.header(" Nueva Orden")
nueva_orden = st.sidebar.text_input("Descripción de la orden")
if st.sidebar.button("Agregar al Sistema"):
    if nueva_orden.strip():
        st.session_state.cola.agregar(nueva_orden.strip())
        st.sidebar.success(" Orden agregada correctamente")
        time.sleep(0.5)
        st.rerun()
    else:
        st.sidebar.error("Escribe una descripción")

# Área principal
col1, col2 = st.columns([3, 1])

with col1:
    st.header(" Órdenes Pendientes")
    df_pendientes = st.session_state.db.obtener_pendientes()
    
    if not df_pendientes.empty:
        st.dataframe(df_pendientes, use_container_width=True)
        
        if st.button("⚡ Procesar Siguiente Orden", type="primary"):
            exito, mensaje = st.session_state.cola.procesar_siguiente()
            if exito:
                st.success(mensaje)
            else:
                st.warning(mensaje)
            time.sleep(0.8)
            st.rerun()
    else:
        st.info("No hay órdenes pendientes en este momento.")

with col2:
    st.header(" Estadísticas")
    total_pendientes = len(df_pendientes)
    st.metric("Pendientes", total_pendientes)
    
    historial = st.session_state.db.obtener_historial()
    total_procesadas = len(historial[historial['estado'] == 'Procesada'])
    st.metric("Procesadas", total_procesadas)

# Historial completo
st.header(" Historial Completo")
if not historial.empty:
    st.dataframe(historial, use_container_width=True)
else:
    st.info("Aún no hay órdenes registradas.")