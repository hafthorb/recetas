from models.usuarios import Usuario
from database.conexion import ConexionDB

# 1. Crear usuario
def crear(usuario: Usuario):
    
    query = """
    INSERT INTO usuarios(nombre, usuario, password, rol)
    VALUES (?, ?, ?, ?);
    """
    args = (usuario.nombre, usuario.usuario, usuario.password, usuario.rol)
    
    conn = None
    cursor = None
    
    try:
        conect = ConexionDB()
        conn, cursor = conect.crear_conexion()
        cursor.execute(query, args)
        
        conn.commit()
        return cursor.lastrowid
        
    finally:
        conect.cerrar_conexion(conn, cursor)
    
# 2. Obtener todos
def obtener_todos():
    
    query = """
    SELECT *
    FROM usuarios;
    """
    
    conn = None
    cursor = None
    
    try:
        conect = ConexionDB()
        conn, cursor = conect.crear_conexion()
        cursor.execute(query)
        
        filas = cursor.fetchall()
        
        usuarios = [
            Usuario(usuario_id=fila[0],
                    nombre=fila[1],
                    usuario=fila[2],
                    password=fila[3],
                    rol=fila[4],
                    activo=fila[5])
            for fila in filas]
        
        return usuarios
    
    finally:
        conect.cerrar_conexion(conn, cursor)
        
# 3. Obtener uno
def obtener_por_id(usuario: Usuario):
    
    query = """
    SELECT *
    FROM usuarios
    WHERE usuario_id = ?;
    """
    args = (usuario.usuario_id,)
    
    conn = None
    cursor = None
    
    try:
        conect = ConexionDB()
        conn, cursor = conect.crear_conexion()
        cursor.execute(query, args)
        
        fila = cursor.fetchone()
        
        if fila is None:
            return None
        
        usuario = Usuario(usuario_id=fila[0],
                          nombre= fila[1],
                          usuario= fila[2],
                          password= fila[3],
                          rol= fila[4],
                          activo= fila[5])
        
        return usuario
    
    finally:
        conect.cerrar_conexion(conn, cursor)
        
# 4. Modificar
def modificar(usuario: Usuario):
    
    query = """
    UPDATE usuarios
    SET
        nombre = ?,
        usuario = ?,
        password = ?,
        rol = ?,
        activo = ?
    WHERE usuario_id = ?;
    """
    args = (usuario.nombre, usuario.usuario, usuario.password, usuario.rol, usuario.activo, usuario.usuario_id)
    
    conn = None
    cursor = None
    
    try:
        conect = ConexionDB()
        conn, cursor = conect.crear_conexion()
        cursor.execute(query, args)
        
        if cursor.rowcount == 0:
            return False
        
        conn.commit()
        return True
    
    finally:
        conect.cerrar_conexion(conn, cursor)
        
# 5. Eliminar usuario
def eliminar(usuario: Usuario):
    
    query = """
    DELETE FROM usuarios
    WHERE usuario_id = ?;
    """
    args = (usuario.usuario_id,)
    
    conn = None
    cursor = None
    
    try:
        conect = ConexionDB()
        conn, cursor = conect.crear_conexion()
        cursor.execute(query, args)
        
        if cursor.rowcount == 0:
            return False
        
        conn.commit()
        return True
    
    finally:
        conect.cerrar_conexion(conn, cursor)
        
# 6. Buscar por usuario
def obtener_usuario(usuario: str):
    
    query = """
    SELECT *
    FROM usuarios
    WHERE usuario = ?;
    """
    args = (usuario,)
    
    conn = None
    cursor = None
    
    try:
        conect = ConexionDB()
        conn, cursor = conect.crear_conexion()
        cursor.execute(query, args)
        
        fila = cursor.fetchone()
        
        if fila is None:
            return None
        
        usuario = Usuario(usuario_id=fila[0],
                          nombre= fila[1],
                          usuario=fila[2],
                          password=fila[3],
                          rol=fila[4],
                          activo=fila[5])
        return usuario
    
    finally:
        conect.cerrar_conexion(conn, cursor)