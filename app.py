import streamlit as st

st.set_page_config(page_title="Quadrado do Número", page_icon="🧮")

st.title("Quadrado do Número")

numero = st.number_input("Digite um número:", value=0.0, step=1.0, format="%.6f")
quadrado = numero ** 2

st.write(f"O quadrado de {numero} é {quadrado}")