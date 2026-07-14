import services.recetaservices as recser
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Formulador - Recetas",
                   layout="wide")

st.subheader("🍞 Gestión de Recetas")
tab1, tab2, tab3, tab4, tab5 = st.tabs(["➕ Crear",
                                        "🕵️ Buscar",
                                        "📋 Listar",
                                        "✏️ Modificar",
                                        "🗑️ Eliminar"])

with tab1:
    
    with st.form("Crear"):
        
        receta = st.text_input("Receta:")
        categoria = st.selectbox("Categoria:", options=["Panadería", "Pastelería", "Tortas Artesanales", "Tres Leches", "Galleteria", "Postres"], index=None)
        rendimiento = st.number_input("Rendimiento (unidades):", min_value=1, max_value=10000000)
        
        crear = st.form_submit_button("➕ Crear")
        
        if crear:
            try:
                recser.crear(receta=receta, categoria=categoria, rendimiento=rendimiento)
                st.success("La receta ha sido creada con éxito")
            
            except ValueError as e:
                st.error(str(e))
                
with tab2:
    
    receta_buscada = st.text_input("Receta:")
    if st.button("🕵️ Buscar"):
        receta_bd = recser.obtener_receta(receta_buscada)
        
        if receta_bd:
            tabla = pd.DataFrame([{"receta_id": receta_bd.receta_id,
                                   "receta": receta_bd.receta,
                                   "categoria": receta_bd.categoria,
                                   "rendimiento": receta_bd.rendimiento}])
            st.dataframe(tabla, hide_index=True)
            
with tab3:
    recetas_bd = recser.obtener_todas()
    tabla = pd.DataFrame([
        {"id":r.receta_id, "receta":r.receta, "categoria":r.categoria, "rendimiento":r.rendimiento}
        for r in recetas_bd
    ])
    st.dataframe(tabla, hide_index=True)
    
    if st.button("🔃 Actualizar"):
        st.rerun()
        
with tab4:
    receta_seleccionada = st.selectbox("Receta:", options= recser.obtener_todas(), format_func= lambda x:x.receta, index=None)
    
    if receta_seleccionada:
        
        with st.form("Modificar"):
            receta = st.text_input("Receta:", value=receta_seleccionada.receta)
                    
            options = ["Panadería", "Pastelería", "Tortas Artesanales", "Tres Leches", "Galleteria", "Postres"]
            index = options.index(receta_seleccionada.categoria)
            categoria = st.selectbox("Categoria:", options=options, index=index)
            rendimiento = st.number_input("Rendimiento (unidades):", value= receta_seleccionada.rendimiento)
            
            modificar = st.form_submit_button("✏️ Modificar")
            
            if modificar:
                
                try:
                    if recser.modificar(receta_id=receta_seleccionada.receta_id,
                                                                            receta=receta,
                                                                            categoria=categoria,
                                                                            rendimiento=rendimiento):
                        st.success("La receta ha sido modificada correctamente")
                    else:
                        st.error("La receta ha modificar no existe")
                
                except ValueError as e:
                    st.error(str(e))
                    
with tab5:
    receta_seleccionada = st.selectbox("Receta:", options=recser.obtener_todas(), format_func=lambda x:x.receta, index=None, key = "Eliminar")
    if receta_seleccionada:
        if st.button("🗑️ Eliminar"):
            try:
                if recser.eliminar(receta_seleccionada):
                    st.success("La receta ha sido eliminada con éxito")
                else: 
                    st.error("La receta ha eliminar no existe")
            
            except ValueError as e:
                st.error(str(e))
                
                        
                
        