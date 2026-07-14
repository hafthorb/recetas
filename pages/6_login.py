import services.usuarioservices as us
import streamlit as st

st.set_page_config(page_title="Login",
    layout="centered"
    )

login = st.container(border=False)

with login:
    st.subheader("🥐 Formulador Le Pain Casteliana")
    
    with st.form("login"):
        usuario = st.text_input("Usuario:")
        password = st.text_input("Contraseña:", type="password")
    
        iniciar = st.form_submit_button("Iniciar Sesión")
        
        if iniciar:
            try:
                usuario = us.iniciar_sesion(usuario, password)

                st.success("Bienvenido")
                
                st.session_state["usuario"] = usuario
                st.session_state["autenticado"] = True
                st.rerun()
            
            except ValueError as e:
                st.error(str(e))