
class Usuario:
    def __init__(self, usuario_id = None, nombre = "", usuario = "", password = "", rol = "", activo = True):
        self.usuario_id = usuario_id
        self.nombre = nombre
        self.usuario = usuario
        self.password = password
        self.rol = rol
        self.activo = activo
        