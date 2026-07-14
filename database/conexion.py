import sqlite3 as sql

class ConexionDB:
    def __init__(self):
        self.path = "database/formulador.db"
        
    def crear_conexion(self):
        conn = sql.connect(self.path)
        conn.execute("PRAGMA foreign_keys = ON")
        cursor = conn.cursor()
        
        return conn, cursor
    
    def cerrar_conexion(self, conn = None, cursor = None):
        if cursor is not None:
            cursor.close()
        
        if conn is not None:
            conn.close()
        