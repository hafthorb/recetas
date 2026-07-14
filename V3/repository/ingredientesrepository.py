from database.conexion import ConexionDB
from models.ingredientes import Ingrediente

# 1. Crear Ingrediente
def crear(ingrediente: Ingrediente):
    
    query = """
    INSERT INTO ingredientes(ingrediente)
    VALUES (?);
    """
    args = (ingrediente.ingrediente,)
    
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
    FROM ingredientes;
    """
    conn = None
    cursor = None
    
    try:
        conect = ConexionDB()
        conn, cursor = conect.crear_conexion()
        cursor.execute(query)
        filas = cursor.fetchall()
        
        if filas is None:
            return None
        
        ingredientes = [
            Ingrediente(ingrediente_id = fila[0], ingrediente = fila[1])
            for fila in filas
        ]
        
        return ingredientes
    
    finally:
            conect.cerrar_conexion(conn, cursor)
            
# 3. Obtener uno
def obtener_por_id(ingrediente: Ingrediente):
    
    query = """
    SELECT *
    FROM ingredientes
    WHERE ingrediente_id = ?;
    """
    args = (ingrediente.ingrediente_id,)
    
    conn = None
    cursor = None
    
    try:
        conect = ConexionDB()
        conn, cursor = conect.crear_conexion()
        cursor.execute(query, args)
        
        fila = cursor.fetchone()
        
        if fila is None:
            return None
        
        ingrediente = Ingrediente(ingrediente_id = fila[0], ingrediente = fila[1])
        
        return ingrediente
    
    finally:
            conect.cerrar_conexion(conn, cursor)
        
# 4. Modificar ingrediente
def modificar(ingrediente: Ingrediente):
    
    query = """
    UPDATE ingredientes
    SET ingrediente = ?
    WHERE ingrediente_id = ?;
    """
    args = (ingrediente.ingrediente, ingrediente.ingrediente_id)
    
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
            
# 5. Eliminar ingrediente
def eliminar(ingrediente: Ingrediente):
    
    query = """
    DELETE FROM ingredientes
    WHERE ingrediente_id = ?;
    """
    args = (ingrediente.ingrediente_id,)
    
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
            
# 6. Obtener por ingrediente
def obtener_por_ingrediente(ingrediente: Ingrediente):
    
    query = """
    SELECT *
    FROM ingredientes
    WHERE ingrediente = ?;
    """
    args = (ingrediente.ingrediente,)
    
    conn = None
    cursor = None
    
    try:
        conect = ConexionDB()
        conn, cursor = conect.crear_conexion()
        cursor.execute(query, args)
        
        fila = cursor.fetchone()
        if fila is None:
            return None
        
        ingrediente = Ingrediente(
            ingrediente_id= fila[0],
            ingrediente= fila[1]
        )
        
        return ingrediente
    
    finally:
        conect.cerrar_conexion(conn, cursor)