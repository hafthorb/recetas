import repository.recetasrepository as recrep
from models.recetas import Receta

def crear(receta: str, categoria: str, rendimiento: int):
    receta = receta.strip().capitalize()
    
    buscar = recrep.obtener_receta(receta)
    
    if buscar:
        raise ValueError(f"La receta ya se encuentra registrada en la base de datos {receta}")
    
    if not receta:
        raise ValueError("Para crear una receta es obligatorio el campo receta")
    
    if categoria is None:
        raise ValueError("Para crear una receta es obligatorio el campo categoria")
    
    receta = Receta(receta=receta, categoria=categoria, rendimiento=rendimiento)
    
    return recrep.crear(receta)

def obtener_receta(receta: str):
    
    if not receta:
        raise ValueError("Para buscar una receta es obligatorio el campo receta")
    receta = receta.strip().capitalize()
    
    return recrep.obtener_receta(receta)

def obtener_todas():
    return recrep.obtener_todos()

def modificar(receta_id: int, receta: str, categoria: str, rendimiento: int):
    
    if not receta:
        raise ValueError("Para modificar una receta es obligatorio el campo receta")
    
    buscar = recrep.obtener_receta(receta)
    
    if buscar is not None and buscar.receta_id != receta_id:
        raise ValueError("La receta ya se encuentra registrada en la base de datos")
    
    receta = receta.strip().capitalize()
    categoria = categoria.strip().capitalize()
    
    receta = Receta(receta_id=receta_id, receta=receta, categoria=categoria, rendimiento=rendimiento)
    
    return recrep.modificar(receta)

def eliminar(receta: Receta):
    return recrep.eliminar(receta)