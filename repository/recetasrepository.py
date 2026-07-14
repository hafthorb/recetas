from models.recetas import Receta
from database.conexion import ConexionDB

# 1. Crear receta
def crear(receta: Receta):
    
    query = """
    INSERT INTO recetas(receta, categoria, rendimiento)
    VALUES (?, ?, ?);
    """
    args = (receta.receta, receta.categoria, receta.rendimiento)
    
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
        
# 2. Obtener todas
def obtener_todos():
    
    query = """
    SELECT * 
    FROM recetas;
    """
    
    conn = None
    cursor = None
    
    try:
        conect = ConexionDB()
        conn, cursor = conect.crear_conexion()
        cursor.execute(query)
        
        filas = cursor.fetchall()
        
        recetas = [
            Receta(receta_id = fila[0], receta = fila[1], categoria = fila[2], rendimiento = fila[3]) 
            for fila in filas
            ]
        
        return recetas

    finally:
        conect.cerrar_conexion(conn, cursor)
        
# 3. Obtener uno
def obtener_uno(receta: Receta):
    
    query = """
    SELECT *
    FROM recetas
    WHERE receta_id = ?;
    """
    args = (receta.receta_id,)
    
    conn = None
    cursor = None
    
    try:
        conect = ConexionDB()
        conn, cursor = conect.crear_conexion()
        cursor.execute(query, args)
        
        fila = cursor.fetchone()
        if fila is None:
            return None
         
        receta = Receta(
            receta_id=fila[0],
            receta=fila[1],
            categoria=fila[2],
            rendimiento=fila[3]
            )
        
        return receta
    
    finally:
        conect.cerrar_conexion(conn, cursor)
        
# 4. Modificar
def modificar(receta: Receta):
    
    query = """
    UPDATE recetas
    SET
        receta = ?,
        categoria = ?,
        rendimiento = ?
    WHERE receta_id = ?;
    """
    args = (receta.receta, receta.categoria, receta.rendimiento, receta.receta_id)
    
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

# 5. Eliminar
def eliminar(receta: Receta):
    
    query = """
    DELETE FROM recetas
    WHERE receta_id = ?;
    """
    args = (receta.receta_id,)
    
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
    
# 6. Obtener por receta
def obtener_receta(receta: int):
    
    query = """
    SELECT *
    FROM recetas
    WHERE receta = ?;
    """
    args = (receta,)
    
    conn = None
    cursor = None
    
    try:
        conect = ConexionDB()
        conn, cursor = conect.crear_conexion()
        cursor.execute(query, args)
        
        receta = cursor.fetchone()
        
        if receta is None:
            return None
        
        receta = Receta(receta_id=receta[0], receta=receta[1], categoria=receta[2], rendimiento=receta[3])
        
        return receta
    
    finally:
        conect.cerrar_conexion(conn, cursor)
    