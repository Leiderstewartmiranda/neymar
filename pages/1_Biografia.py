import streamlit as st

st.title("📖 Biografía de Neymar Jr")

st.write("""
Neymar da Silva Santos Júnior nació el **5 de febrero de 1992** en Mogi das Cruzes, Brasil.  
Desde muy pequeño mostró un gran talento para el fútbol.
""")

opcion = st.selectbox("Explora la biografía:", ["Infancia", "Debut profesional", "Vida personal"])

if opcion == "Infancia":
    st.subheader("👶 Infancia")
    st.write("Neymar jugaba al fútbol en las calles de Brasil y se destacó rápidamente en equipos juveniles.")
    st.image("https://radiomitre.cienradios.com/resizer/v2/JFLO466OEZATXAU5BALHTJGV2Y.png?auth=0e834c0afd14b924cd44f7f9764493f12c30492ffd99729cba60b74ff032e508&width=1440&height=720", use_container_width=True)

elif opcion == "Debut profesional":
    st.subheader("⚽ Debut profesional")
    st.write("Debutó en el **Santos FC** en 2009 y se convirtió en una de las mayores promesas del fútbol brasileño.")
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/2/23/Neymar_Junior_the_Future_of_Brazil_2.jpg/1024px-Neymar_Junior_the_Future_of_Brazil_2.jpg", use_container_width=True)

elif opcion == "Vida personal":
    st.subheader("🏡 Vida personal")
    st.write("Neymar es muy cercano a su familia, especialmente a su hijo Davi Lucca.")
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/d/d1/ConfedCup2013Champions14.jpg/1280px-ConfedCup2013Champions14.jpg", use_container_width=True)
