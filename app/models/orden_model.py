from bson.objectid import ObjectId
from app.extensions import mongo


class OrdenModel:
    @property
    def collection(self):
        return mongo.db.ordenes

    def crear(self, datos):
        
        obligatorios = ["codOrden", "fecha", "proveedor"]
        faltantes = [campo for campo in obligatorios if campo not in datos]

        if faltantes:
            raise ValueError(f"Faltan los siguientes campos: {', '.join(faltantes)}")

        if "estado" not in datos:
            datos["estado"] = "pendiente"

        resultado = self.collection.insert_one(datos)
        return str(resultado.inserted_id)

    def buscar_por_id(self, id):
        if not id:
            return None
        return self.collection.find_one({"_id": ObjectId(id)})

    def listar_todos(self):
        return list(self.collection.find())

    def buscar_por_campo(self, filtro):
        return list(self.collection.find(filtro))
