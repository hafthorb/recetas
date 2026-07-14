import services.recetaservices as recser
import services.detalleservices as detser
from models.recetas import Receta
import pandas as pd

def factor(receta: Receta, producir: int):
    
    if receta is None:
        raise ValueError("Para calcular una receta es obligatorio el campo receta")
    
    if producir is None:
        raise ValueError("Para calcular una receta es obligatorio el campo unidades a producir")
    factor_conversion = producir/receta.rendimiento
    
    ingredientes = pd.DataFrame([{
        "ingrediente": ingrediente.ingrediente,
        "cantidad": round(ingrediente.cantidad*factor_conversion),
        "etapa": ingrediente.etapa
    }
                                 for ingrediente in detser.buscar_detalles_receta(receta)])
    
    return ingredientes
    
    