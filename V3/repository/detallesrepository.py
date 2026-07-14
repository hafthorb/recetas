from models.recetas_detalle import RecetaDetalle
from database.conexion import ConexionDB
from models.recetas import Receta
from models.recetas_detalle import RecetaDetalleVista

# 1. Crear detalle
def crear(detalle: RecetaDetalle):
    
    query = """
    INSERT INTO detalles(receta_id, ingrediente_id, cantidad, etapa)
    VALUES (?, ?, ?, ?);
    """
    args = (detalle.receta_id, detalle.ingrediente_id, detalle.cantidad, detalle.etapa)
    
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
        
# 2. Obtener detalles por receta
def obtener_ingredientes_receta(receta: Receta):
    
    query = """
    SELECT d.detalle_id, r.receta, i.ingrediente, d.cantidad, d.etapa
    FROM recetas r
    JOIN detalles d
    ON r.receta_id = d.receta_id
    JOIN ingredientes i
    ON i.ingrediente_id = d.ingrediente_id
    WHERE r.receta = ?;
    """
    args = (receta.receta,)
    
    conn = None
    cursor = None
    
    try:
        conect = ConexionDB()
        conn, cursor = conect.crear_conexion()
        cursor.execute(query, args)
        filas = cursor.fetchall()
        detalles = [
            RecetaDetalleVista(detalle_id = fila[0],
                                receta= fila[1],
                               ingrediente= fila[2],
                               cantidad= fila[3],
                               etapa= fila[4])
            for fila in filas
        ]
        
        return detalles
    
    finally:
        conect.cerrar_conexion(conn, cursor)

# 3. Modificar detalles
def modificar_detalle(detalle: RecetaDetalle):
    
    query = """
    UPDATE detalles
    SET
        ingrediente_id = ?,
        cantidad = ?,
        etapa = ?
    WHERE detalle_id = ?;
    """
    args = (detalle.ingrediente_id,
            detalle.cantidad,
            detalle.etapa,
            detalle.detalle_id)
    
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
        
# 4. Elimina detalle
def eliminar(detalle: RecetaDetalle):
    
    query = """
    DELETE FROM detalles
    WHERE detalle_id = ?;
    """
    args = (detalle.detalle_id,)
    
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
        
# 5. Eliminar detalles de una receta
def eliminar_todos_detalles(receta: Receta):
    
    query = """
    DELETE FROM detalles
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
    
def buscar_detalle(detalle: RecetaDetalle):
    
    query = """
    SELECT *
    FROM detalles
    WHERE receta_id = ?  AND ingrediente_id = ? AND cantidad = ? AND etapa = ?;
    """
    args = (detalle.receta_id, detalle.ingrediente_id, detalle.cantidad, detalle.etapa)
    
    conn = None
    cursor = None
    
    try:
        conect = ConexionDB()
        conn, cursor = conect.crear_conexion()
        cursor.execute(query, args)

        detalle = cursor.fetchone()

        if detalle is None:
            return None
        
        detalle = RecetaDetalle(
            detalle[0],
            detalle[1],
            detalle[2],
            detalle[3],
            detalle[4]
        )
        return detalle
    finally:
        conect.cerrar_conexion(conn, cursor)
    
        