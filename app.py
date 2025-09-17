import streamlit as st

st.set_page_config(page_title="Proyecto Neymar Jr", page_icon="⚽", layout="wide")

st.title("Neymar Jr ⚽🇧🇷")
st.write("""
Bienvenido al proyecto de Streamlit dedicado a **Neymar Jr**, uno de los futbolistas más reconocidos del mundo.  
En este proyecto encontrarás su biografía, detalles de su carrera profesional y un análisis estadístico de su rendimiento.
""")

st.image(
    "https://upload.wikimedia.org/wikipedia/commons/e/e3/Neymar_Jr._with_Al_Hilal%2C_3_October_2023_-_03_%28cropped%29_version_2.jpg",
    caption="Neymar Jr en la Selección de Brasil",
    use_container_width=True
)
