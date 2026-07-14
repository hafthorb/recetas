import streamlit as st
import services.formuladorservices as forser
import services.recetaservices as recser

st.set_page_config(layout="centered",
                   page_title="Formulador - Formulador")

st.subheader("➗ Formulador")
receta = st.selectbox("Receta:", options= recser.obtener_todas(), format_func= lambda x:x.receta, index=None)
unidades = st.number_input("Unidadades a producir:",min_value=0, max_value=1000000, value=None)

if st.button("Calcular"):
    st.divider()
    st.subheader("Ingredientes")
    try:
        st.dataframe(forser.factor(receta, unidades), hide_index=True)
    
    except ValueError as e:
        st.error(str(e))