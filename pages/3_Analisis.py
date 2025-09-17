import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📊 Análisis Estadístico de Neymar Jr")

# Datos (puedes cargarlos de CSV si quieres en data/neymar_stats.csv)
data = {
    "Temporada": ["2017/18", "2018/19", "2019/20", "2020/21", "2021/22"],
    "Goles": [28, 23, 19, 17, 15],
    "Asistencias": [16, 13, 12, 11, 10],
    "Partidos": [30, 28, 27, 25, 22]
}
df = pd.DataFrame(data)

st.subheader("📋 Tabla de estadísticas")
st.dataframe(df)

# Gráfico de Barras
st.subheader("⚽ Goles por temporada")
fig, ax = plt.subplots()
ax.bar(df["Temporada"], df["Goles"], color="green")
ax.set_ylabel("Goles")
st.pyplot(fig)

# Gráfico de Líneas
st.subheader("🎯 Asistencias por temporada")
fig, ax = plt.subplots()
ax.plot(df["Temporada"], df["Asistencias"], marker="o", linestyle="-", color="blue")
ax.set_ylabel("Asistencias")
st.pyplot(fig)

# Gráfico Circular
st.subheader("📊 Distribución entre goles y asistencias")
fig, ax = plt.subplots()
valores = [df["Goles"].sum(), df["Asistencias"].sum()]
etiquetas = ["Goles", "Asistencias"]
ax.pie(valores, labels=etiquetas, autopct="%1.1f%%", colors=["gold", "skyblue"])
st.pyplot(fig)

st.write("""
El análisis muestra cómo Neymar mantiene un alto rendimiento combinando goles y asistencias,
lo que refleja su importancia tanto como anotador como generador de juego.
""")
