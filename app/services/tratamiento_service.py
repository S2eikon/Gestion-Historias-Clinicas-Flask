from app.models.tratamiento_model import TratamientoModel


class TratamientoService:
    def __init__(self):
        self.model = TratamientoModel()

    def listar(self, nombre=None):
        if nombre:
            return list(self.model.collection.find({
                "$or": [
                    {"nombre": {"$regex": nombre, "$options": "i"}},
                    {"medicamentos": {"$regex": nombre, "$options": "i"}}
                ]
            }))
        return self.model.listar_todos()

    def buscar_por_id(self, id):
        return self.model.buscar_por_id(id)

    def crear(self, datos):
        return self.model.crear(datos)
