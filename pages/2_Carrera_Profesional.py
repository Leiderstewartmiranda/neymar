import streamlit as st

st.title("🏆 Carrera Profesional de Neymar Jr")

st.write("""
Neymar ha jugado en clubes de renombre internacional y ha dejado huella en cada etapa de su carrera.
""")

opcion = st.radio("Etapas de la carrera:", ["Santos FC", "FC Barcelona", "PSG", "Selección de Brasil"])

if opcion == "Santos FC":
    st.subheader("⚪⚫ Santos FC")
    st.write("Ganó la Copa Libertadores en 2011 con Santos.")
    st.image("https://images.ctfassets.net/3mv54pzvptwz/7Jj4ryLGJazS8pDUlCK2Vg/10b71577e0270c8158d669b5fca17aa9/54331642772_05fa9ffe6b_o_dentro.jpg", use_container_width=True)

elif opcion == "FC Barcelona":
    st.subheader("🔵🔴 FC Barcelona")
    st.write("Formó parte del famoso tridente MSN junto a Messi y Suárez, ganando la Champions en 2015.")
    st.image("https://images.ctfassets.net/3mv54pzvptwz/5CB9Dp24gy7mscUp73o8Zl/d9733c7c31fd7f78d5a134ed475d023e/Foto-1-Destaque-5.jpg", use_container_width=True)

elif opcion == "PSG":
    st.subheader("🔴🔵 Paris Saint-Germain")
    st.write("En 2017 se convirtió en el fichaje más caro de la historia (€222M).")
    st.image("https://img2.rtve.es/i/?w=1600&i=1620429857884.jpg", use_container_width=True)

elif opcion == "Selección de Brasil":
    st.subheader("🇧🇷 Selección de Brasil")
    st.write("Es uno de los máximos goleadores históricos de la Selección Brasileña y campeón olímpico en 2016.")
    st.image("https://img.asmedia.epimg.net/resizer/v2/BN2EQK2IE24AAAKFOXGHHMVYSI.JPG?auth=9d301df650fb94e91fbc19da1ebe086d758d1461f0f4cf2bd5d99e6a08c86304&width=1200&height=675&focal=2267%2C992", use_container_width=True)
