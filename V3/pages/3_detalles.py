import streamlit as st
import services.detalleservices as detser
import services.recetaservices as recser
import services.ingredienteservices as ingser
import pandas as pd

st.set_page_config(
    page_title= "Formulador - Detalles"
)

st.subheader("📝 Gestión de Detalles")

tab1, tab2, tab3, tab4 = st.tabs(
    ["➕ Crear", "🕵️ Buscar", "✏️ Modificar", "🗑️ Eliminar"]
)

with tab1:
    
    with st.form("crear"):
        receta = st.selectbox("Receta:", options=recser.obtener_todas(), index=None, format_func=lambda x:x.receta)
        ingrediente = st.selectbox("Ingrediente:", options=ingser.obtener_todos(), index=None, format_func=lambda x:x.ingrediente)
        cantidad = st.number_input("Cantidad en gramos:", min_value=1.0, max_value=100000000.0, value=None, step=1.0)
        etapa = st.text_input("Etapa:", value=None)
        
        crear = st.form_submit_button("➕ Crear")
        
        if crear:
            try:
                if not receta or not ingrediente:
                    st.error("Para crear un detalle es obligatorio los campos receta e ingrediente")
                else:
                    detalle = detser.crear(receta_id=receta.receta_id, ingrediente_id=ingrediente.ingrediente_id, cantidad=cantidad, etapa=etapa)
                    st.success(f"El detalle de la receta ha sido creado con éxito id:{detalle}") 
                
            except ValueError as e:
                st.error(str(e))

with tab2:
    
    receta_buscada = st.selectbox("Receta:", options=recser.obtener_todas(), format_func=lambda x:x.receta, index=None)
    
    if receta_buscada:
        tabla = pd.DataFrame([{
                               "receta": detalle.receta,
                               "ingrediente": detalle.ingrediente,
                               "cantidad": detalle.cantidad,
                               "etapa": detalle.etapa} for detalle in detser.buscar_detalles_receta(receta_buscada)])
        if tabla.shape[0] == 0:
            st.error("La receta no tiene detalles cargados")
        else:
            st.dataframe(tabla, hide_index=True)
            
with tab4:
    
    st.subheader("Eliminar todos los detalles")
    receta_eliminar = st.selectbox("Receta:", options=recser.obtener_todas(), format_func=lambda x:x.receta, index=None, key = "eliminar")
    
    if st.button("🗑️ Eliminar"):
        try:
                detser.eliminar_todos_detalles(receta_eliminar)
                st.success(f"Todos los detalles de la receta {receta_eliminar.receta} han sido eliminados")
        except ValueError as e:
                st.error(str(e))
                
    st.divider()
    
    st.subheader("Eliminar detalle")
    
    receta_eliminar = receta_eliminar = st.selectbox("Receta:", options=recser.obtener_todas(), format_func=lambda x:x.receta, index=None, key = "eliminar_detalle")
    
    if receta_eliminar:
        detalle_eliminar = st.selectbox("Ingrediente:", options=detser.buscar_detalles_receta(receta_eliminar), format_func=lambda x:x.ingrediente, index=None)
        
        if st.button("🗑️ Eliminar", key = "eliminar_button"):
            try:
                detser.eliminar_detalle(detalle_eliminar)
                st.success(f"El detalle {detalle_eliminar.ingrediente} ha sido eliminado de la receta {receta_eliminar.receta}")
        
            except ValueError as e:
                st.error(str(e))
    
        