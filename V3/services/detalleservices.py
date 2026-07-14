import repository.detallesrepository as repdet
from models.recetas import Receta
from models.recetas_detalle import RecetaDetalle

def crear(receta_id: int, ingrediente_id: int, cantidad: float, etapa: str):
    
    if cantidad is None:
        raise ValueError("Para crear un detalle es obligatorio el campo cantidad")
    
    if etapa is None:
        raise ValueError("Para crear un detalle es obligatorio el campo etapa")
    
    etapa = etapa.strip().capitalize()
    
    detalle = RecetaDetalle(receta_id=receta_id, ingrediente_id=ingrediente_id, cantidad=cantidad, etapa=etapa)
    buscar = repdet.buscar_detalle(detalle)
    
    if buscar is not None:
        raise ValueError("El detalle ya se encuentra registrado en la base de datos")
    
    return repdet.crear(detalle)

def buscar_detalles_receta(receta:Receta):
    return repdet.obtener_ingredientes_receta(receta)

def eliminar_todos_detalles(receta: Receta):
    return repdet.eliminar_todos_detalles(receta)
    
def eliminar_detalle(detalle: RecetaDetalle):
    return repdet.eliminar(detalle)