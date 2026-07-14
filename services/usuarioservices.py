from models.usuarios import Usuario
import repository.usuariosrepository as ur

# 1. Crear usuario
def crear(nombre: str, usuario: str, password: str, rol: str):
    
    nombre = nombre.strip().title()
    usuario = usuario.strip().lower()
    password = password.strip()
    
    if not nombre:
        raise ValueError("Para crear un usuario es obligatorio el campo nombre.")
    
    if not usuario:
        raise ValueError("Para crear un usuario es obligatorio el campo usuario")
    
    if not password:
        raise ValueError("Para crear un usuario es obligatorio el campo password")
    
    if not rol:
        raise ValueError("Para crear un usuario es obligatorio el campo rol")
    
    if ur.obtener_usuario(usuario) is not None:
        raise ValueError("El usuario ya se encuentra registrado en la base de datos")
    
    user = Usuario(nombre=nombre, usuario=usuario, password=password, rol=rol)
    
    return ur.crear(user)

# 2. Iniciar Sesion
def iniciar_sesion(usuario: str, password: str):
    
    usuario = usuario.strip().lower()
    password = password.strip()
    
    if usuario == "" and password == "":
        raise ValueError("Ingrese el usuario y la contraseña")
    
    user = ur.obtener_usuario(usuario)

    if user is None:
        raise ValueError("El usuario no se encuentra registrado")
    
    if user.activo == 0:
        raise ValueError("El usuario ingresado se encuentra inactivo")
    
    if user.password != password:
        raise ValueError("La contraseña es incorrecta")
    
    return user

# 3. Obtener todos
def obtener_todos():
    return ur.obtener_todos()

# 4. Obtener por id
def obtener_por_id(usuario: Usuario):
    return ur.obtener_por_id(usuario.usuario_id)

# 5. Modificar
def modificar(usuario_id: int, nombre: str, usuario: str, password: str, rol: str, activo = int):
    
    nombre = nombre.strip().title()
    usuario = usuario.strip().lower()
    password = password.strip()

    if not usuario:
        raise ValueError("Para modificar un usuario se debe ingresar el usuario")
    
    if not nombre:
            raise ValueError("Para modificar un usuario se debe ingresar el nombre")
        
    if not password:
        raise ValueError("Para modificar un usuario se debe ingresar una contraseña")
    
    usuario_bd = ur.obtener_usuario(usuario)
    
    if usuario_bd is not None and usuario_bd.usuario_id != usuario_id:
        raise ValueError("El nuevo usuario no se encuentra disponible")

    user = Usuario(usuario_id=usuario_id,
                   nombre=nombre,
                   usuario=usuario,
                   password=password,
                   rol=rol,
                   activo=activo)
    
    return ur.modificar(user)

# 6. Eliminar
def eliminar(usuario: Usuario):
    if not usuario:
        raise ValueError("Para eliminar un usuario es obligatorio seleccionar el usuario")
    return ur.eliminar(usuario)
    
# 7. Obtener todos
def obtener_todos():
    return ur.obtener_todos()

# 8. obtener por id
def obtener_por_id(usuario: Usuario):
    return ur.obtener_por_id(usuario)

# 9. obtener por usuario
def obtener_por_usuario(usuario: str):
    return ur.obtener_usuario(usuario)
    
    