from app.models.proveedor_model import ProveedorModel


class ProveedorService:
    def __init__(self):
        self.model = ProveedorModel()

    def listar(self, nombre=None):
        if nombre:
            return list(self.model.collection.find({"nombre": {"$regex": nombre, "$options": "i"}}))
        return self.model.listar_todos()

    def buscar_por_id(self, id):
        return self.model.buscar_por_id(id)

    def crear(self, datos):
        
        return self.model.crear(datos)
