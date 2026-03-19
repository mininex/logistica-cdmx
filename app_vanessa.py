import streamlit as st
import pandas as pd
import numpy as np

# 1. Título Profesional
st.set_page_config(page_title="Logística CDMX", page_icon="📦")
st.title("📦 Monitor de Entregas: CDMX")
st.markdown("Análisis de Big Data para optimización de rutas y paquetes perdidos.")

# 2. GENERACIÓN DE BIG DATA (Simulando 5,000 paquetes)
np.random.seed(42)
delegaciones = ['Cuauhtémoc', 'Benito Juárez', 'Iztapalapa', 'Venustiano Carranza', 'Miguel Hidalgo']
data_logistica = {
    'Delegación': np.random.choice(delegaciones, 5000),
    'Estado': np.random.choice(['Entregado', 'Perdido', 'Retrasado'], 5000, p=[0.8, 0.1, 0.1]),
    'Costo_Envío': np.random.uniform(50, 200, 5000)
}
df = pd.DataFrame(data_logistica)

# 3. FILTRADO DE DATOS (Solo queremos ver los 'Perdidos')
df_perdidos = df[df['Estado'] == 'Perdido']

# 4. EL PODER DEL GROUPBY (Contamos cuántos se perdieron por delegación)
# Esta es la función que te enseñé de tu plantilla
resumen_perdidos = df_perdidos.groupby('Delegación').size().reset_index(name='Total_Perdidos')

# 5. VISUALIZACIÓN EN TU DASHBOARD
st.subheader("🚩 Paquetes Perdidos por Delegación")
st.bar_chart(resumen_perdidos.set_index('Delegación'))

# Mostramos una métrica de impacto económico
costo_total_perdida = df_perdidos['Costo_Envío'].sum()
st.metric(label="Pérdida Económica Total", value=f"${costo_total_perdida:,.2f} MXN", delta="- Crítico")

# Tabla detallada para la consultora
st.write("Detalle de incidencias por zona:")
st.dataframe(resumen_perdidos)