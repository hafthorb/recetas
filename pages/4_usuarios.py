import streamlit as st
import services.usuarioservices as us
import pandas as pd

st.set_page_config(layout="wide", page_title= "Formulador - Usuarios")
st.subheader("👤 Gestión de Usuarios")
tab1, tab2, tab3, tab4, tab5 = st.tabs(["➕ Crear", "🕵️ Buscar", "📋 Listar", "✏️ Modificar", "🗑️ Eliminar"])
usuarios = us.obtener_todos()

with tab1:
    with st.container(border=False):
        
        with st.form("CrearUsuario"):
            nombre = st.text_input("Nombre")
            usuario = st.text_input("Usuario")
            password = st.text_input("Contraseña", type="password")
            rol = st.selectbox("Rol", options=["Admin", "Gerente", "Operario"], index=None)
                
            crear = st.form_submit_button("➕ Crear Usuario")
            if crear:
                try:
                    usuario_id = us.crear(nombre, usuario, password, rol)
                    st.success(f"El usuario ha sido creado con éxito id:{usuario_id}")
                    
                except ValueError as e:
                    st.error(str(e))

                    
with tab2:
    usuario = st.text_input("Usuario:").strip().lower()
    
    if st.button("🕵️ Buscar Usuario"):
        
        if usuario is None:
            st.error("Para buscar los datos de usuario es obligatorio ingresar el usuario")
        
        usuario = us.obtener_por_usuario(usuario)
        if usuario is not None:
                tabla = pd.DataFrame([[usuario.usuario_id, usuario.nombre, usuario.usuario, usuario.password, usuario.rol, usuario.activo]],
                                         columns=["id", "nombre", "usuario", "password", "rol", "activo"])
                st.dataframe(tabla, hide_index=True)
        
        else:
            st.error("El usuario no se encuentra registrado en la base de datos")
            
with tab3:
    usuarios = us.obtener_todos()
    tabla = pd.DataFrame(
                        [{"id":u.usuario_id,
                          "nombre":u.nombre,
                          "usuario":u.usuario,
                          "password":u.password,
                          "rol":u.rol,
                          "activo":u.activo}
                          for u in usuarios])
    st.dataframe(tabla, hide_index=True)
    
    if st.button("🔃 Actualizar"):
        st.rerun()
    
with tab4:
    usuario_seleccionado = st.selectbox("Usuario:", options=usuarios, format_func= lambda x:x.usuario, index=None, key = "modificar")

    if usuario_seleccionado:
        with st.form("form_usuario"):
            nombre = st.text_input("Nombre:", value=usuario_seleccionado.nombre)
            password = st.text_input("Contraseña:", value= usuario_seleccionado.password, type="password")
                    
            opciones = ["Admin", "Gerente", "Operario"]
            indice_rol = opciones.index(usuario_seleccionado.rol)  
            rol = st.selectbox("Rol:", options=opciones, index=indice_rol)
            activo = st.checkbox("Activo", value=usuario_seleccionado.activo)
            
            guardar = st.form_submit_button("✏️ Modificar")
            
            if guardar:
                try:
                    us.modificar(usuario_seleccionado.usuario_id,
                                nombre,
                                usuario_seleccionado.usuario,
                                password,
                                rol,
                                activo)  
                    st.success("El usuario ha sido modificado con éxito")
                
                except Exception as e:
                    st.error(str(e))
                    
with tab5:
    usuario_seleccionado = st.selectbox("Usuario:", options= usuarios, index=None, format_func= lambda x:x.usuario, key = "eliminar")
    if st.button("🗑️ Eliminar"):
        try:
            us.eliminar(usuario_seleccionado)
            st.success("El usuario ha sido eliminado correctamente")
        
        except ValueError as e:
            st.error(str(e))