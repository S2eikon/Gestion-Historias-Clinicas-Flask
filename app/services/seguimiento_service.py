from app.models.seguimiento_model import SeguimientoModel


class SeguimientoService:
    def __init__(self):
        self.model = SeguimientoModel()

    def listar(self, estado=None, orden=None):
        filtro = {}
        if estado:
            filtro["estado"] = {"$regex": estado, "$options": "i"}
        if orden:
            filtro["orden"] = {"$regex": orden, "$options": "i"}

        if filtro:
            return self.model.buscar_por_campo(filtro)
        return self.model.listar_todos()

    def buscar_por_id(self, id):
        return self.model.buscar_por_id(id)

    def crear(self, datos):
        return self.model.crear(datos)
