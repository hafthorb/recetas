import repository.ingredientesrepository as ir
from models.ingredientes import Ingrediente

def crear(ingrediente: str):
    
    if not ingrediente:
        raise ValueError("Para crear un ingrediente es obligatorio ingresar el nombre del ingrediente")
    
    ingrediente = ingrediente.strip().capitalize()
    ingrediente = Ingrediente(ingrediente=ingrediente)
    buscar = ir.obtener_por_ingrediente(ingrediente)

    if buscar:
        raise ValueError("EL ingrediente ya se encuentra registrado en la base de datos")

    return ir.crear(ingrediente)

def obtener_por_ingrediente(ingrediente: str):
    
    ingrediente = ingrediente.strip().capitalize()
    
    if not ingrediente:
        raise ValueError("Para buscar un ingrediente se debe ingresar el nombre del ingrediente")
    
    ingrediente = Ingrediente(ingrediente=ingrediente)
    
    return ir.obtener_por_ingrediente(ingrediente)

def obtener_todos():
    return ir.obtener_todos()

def eliminar(ingrediente: Ingrediente):
    return ir.eliminar(ingrediente)