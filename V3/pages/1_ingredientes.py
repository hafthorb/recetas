import streamlit as st
import services.ingredienteservices as ingser
import pandas as pd

st.subheader("📦 Ingredientes")

tab1, tab2, tab3, tab4, tab5 = st.tabs(["➕ Crear", "🕵️ Buscar", "📋 Listar", "✏️ Modificar", "🗑️ Eliminar"])
st.set_page_config(layout="wide",
                   page_title="Formulador - Ingredientes")

with tab1:
    
    with st.form("Crear Ingrediente"):
        
        ingrediente = st.text_input("Ingrediente:")
        crear = st.form_submit_button("➕ Crear")
        
        if crear:
            try:
                ingrediente_id = ingser.crear(ingrediente)
                st.success(f"Ingrediente creado con exito id: {ingrediente_id}")

            except ValueError as e:
                st.error(str(e))
                
with tab2:
    
    ingrediente_buscado = st.text_input("Ingrediente:")
    
    if st.button("🕵️ Buscar"):
        
        try:
            ingrediente = ingser.obtener_por_ingrediente(ingrediente_buscado)
                    
            if ingrediente is not None:
                tabla = pd.DataFrame([[ingrediente.ingrediente_id,
                                              ingrediente.ingrediente]],
                                             columns=["id", "ingrediente"])
                st.dataframe(tabla, hide_index=True)
                
        except ValueError as e:
            st.error(str(e))
            
with tab3:
    
    try:
        ingredientes = ingser.obtener_todos()
        tabla = pd.DataFrame([{
            "id": i.ingrediente_id,
            "ingrediente": i.ingrediente
        } for i in ingredientes])
        st.dataframe(tabla, hide_index=True)
        
    except ValueError as e:
        st.error(str(e))
        
    if st.button("🔃 Actualizar"):
        st.rerun()
        
with tab4:
    
    ingrediente_seleccionado = st.selectbox("Ingrediente:",ingser.obtener_todos(), format_func= lambda x:x.ingrediente, index=None)
    
    if ingrediente_seleccionado:
        
        with st.form("Modificar"):
            
            st.text_input("Ingrediente:", value=ingrediente_seleccionado.ingrediente)
            
            modificar = st.form_submit_button("✏️ Modificar")
            
            if modificar:
                try:
                    ingser.modificar(ingrediente_seleccionado.ingrediente)
                    st.success("El ingrediente ha sido modificado con éxito")
                    
                except ValueError as e:
                    st.error(str(e))
                    
with tab5:
    ingrediente_seleccionado = st.selectbox("Ingrediente:", ingser.obtener_todos(), format_func= lambda x:x.ingrediente, index=None, key = "eliminar")
    
    if st.button("🗑️ Eliminar"):
               
        eliminar = ingser.eliminar(ingrediente_seleccionado)
        if eliminar:
            st.success("El ingrediente ha sido eliminado con correctamente")
            
        else:
            st.error("El ingrediente no pudo ser eliminado")
        
        
        