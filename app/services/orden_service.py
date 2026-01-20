from app.models.orden_model import OrdenModel


class OrdenService:
    def __init__(self):
        self.model = OrdenModel()

    def listar(self, codOrden=None, proveedor=None):
        filtro = {}
        if codOrden:
            filtro["codOrden"] = {"$regex": codOrden, "$options": "i"}
        if proveedor:
            filtro["proveedor"] = {"$regex": proveedor, "$options": "i"}

        if filtro:
            return self.model.buscar_por_campo(filtro)
        return self.model.listar_todos()

    def buscar_por_id(self, id):
        return self.model.buscar_por_id(id)

    def crear(self, datos):
        return self.model.crear(datos)
