class RecetaDetalle:
    def __init__(self, detalle_id = None, receta_id = None, ingrediente_id = None, cantidad = None, etapa = ""):
        self.detalle_id = detalle_id
        self.receta_id = receta_id
        self.ingrediente_id = ingrediente_id
        self.cantidad = cantidad
        self.etapa = etapa

class RecetaDetalleVista:
    def __init__(self, detalle_id =None, receta = "", ingrediente = "", cantidad = None, etapa = ""):
        self.detalle_id = detalle_id
        self.receta = receta
        self.ingrediente = ingrediente
        self.cantidad = cantidad
        self.etapa = etapa
        