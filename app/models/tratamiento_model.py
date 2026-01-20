from bson.objectid import ObjectId
from app.extensions import mongo

class TratamientoModel:
    @property
    def collection(self):
        return mongo.db.tratamientos

    def crear(self, datos):
        obligatorios = ["codTratamiento", "nombre", "fechaInicio", "estado", "medicamentos", "doctor"]
        faltantes = [] 
        for campo in obligatorios:
            if campo not in datos: 
                faltantes.append(campo) 

        if faltantes:
            raise ValueError(f"Faltan los siguientes campos: {', '.join(faltantes)}")
        return self.collection.insert_one(datos).inserted_id

    def buscar_por_id(self, trat_id):
        if not trat_id:
            return None
        return self.collection.find_one({"_id": ObjectId(trat_id)})

    def listar_todos(self):
        return list(self.collection.find())

    def actualizar(self, trat_id, cambios):
        if not cambios:
            return None
        return self.collection.update_one({"_id": ObjectId(trat_id)}, {"$set": cambios})

    def eliminar(self, trat_id):
        return self.collection.delete_one({"_id": ObjectId(trat_id)})
