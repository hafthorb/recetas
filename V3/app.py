import streamlit as st

#if "usuario" not in st.session_state:
#    st.switch_page("pages/0_login.py")

st.set_page_config(
    page_title= "Formulador",
    page_icon= "🥐"
)

ingredientes = st.Page("pages/1_ingredientes.py", title="📦 Gestión de Ingredientes")
recetas = st.Page("pages/2_recetas.py", title="🍞 Gestión de Recetas")
detalles = st.Page("pages/3_detalles.py", title="📝 Gestión de Detalles")
usuarios = st.Page("pages/4_usuarios.py", title="👤 Gestión de Usuarios")
formulador = st.Page("pages/5_formulador.py", title="➗ Formulador", default=True)

if st.session_state.get("autenticado", False):
    usuario = st.session_state["usuario"]
    
    if st.session_state["usuario"].rol == "Admin" or st.session_state["usuario"].rol == "Gerente":
        pagina = st.navigation([
            formulador,
            ingredientes,
            recetas,
            detalles,
            usuarios
            ])
        
        
        with st.sidebar:
            st.write(f"👤 {usuario.usuario}")
            
            if st.button("🚪 Cerrar sesión"):
                st.session_state.pop("usuario", None)
                st.session_state.pop("autenticado", None)
                st.rerun()
            
    
    else:
        pagina = st.navigation([
            formulador,
            ingredientes,
            recetas
        ])
        
        with st.sidebar:
            st.write(f"👤 {usuario.usuario}")
                    
            if st.button("🚪 Cerrar sesión"):
                st.session_state.pop("usuario", None)
                st.session_state.pop("autenticado", None)
                st.rerun()
    
else:

    pagina = st.navigation([
        st.Page("pages/6_login.py")
    ])

pagina.run()