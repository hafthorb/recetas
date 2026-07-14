from conexion import ConexionDB

conect = ConexionDB()
conn, cursor = conect.crear_conexion()

# 1. Crear tabla de ingredientes
query_ingredientes = """
CREATE TABLE IF NOT EXISTS ingredientes(
    ingrediente_id INTEGER PRIMARY KEY,
    ingrediente TEXT NOT NULL UNIQUE
);
"""
cursor.execute(query_ingredientes)

# 2. Crear tabla de recetas
query_recetas = """
CREATE TABLE IF NOT EXISTS recetas(
    receta_id INTEGER PRIMARY KEY,
    receta TEXT NOT NULL UNIQUE,
    categoria TEXT NOT NULL,
    rendimiento INTEGER NOT NULL CHECK(rendimiento > 0)
);
"""
cursor.execute(query_recetas)

# 3. Crear tabla de detalles
query_detalles = """
CREATE TABLE IF NOT EXISTS detalles(
    detalle_id INTEGER PRIMARY KEY,
    receta_id INTEGER NOT NULL,
    ingrediente_id INTEGER NOT NULL,
    cantidad REAL NOT NULL CHECK(cantidad > 0),
    etapa TEXT NOT NULL,
    FOREIGN KEY (receta_id) REFERENCES recetas(receta_id),
    FOREIGN KEY (ingrediente_id) REFERENCES ingredientes(ingrediente_id),
    UNIQUE (receta_id, ingrediente_id, cantidad, etapa)
);
"""
cursor.execute(query_detalles)

# 4. Crear tabla de usuarios
query_usuarios = """
CREATE TABLE IF NOT EXISTS usuarios(
    usuario_id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    usuario TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    rol TEXT NOT NULL,
    activo INTEGER NOT NULL DEFAULT 1
);
"""
cursor.execute(query_usuarios)

conn.commit()
conect.cerrar_conexion(conn, cursor)
