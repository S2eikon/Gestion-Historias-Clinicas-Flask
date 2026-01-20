from bson.objectid import ObjectId
from datetime import datetime
from app.extensions import mongo

class MedicamentoModel:
    @property
    def collection(self):
        return mongo.db.medicamentos

    def listar_todos(self):
        return list(self.collection.find())

    def buscar_por_id(self, id_medicamento):
        try:
            return self.collection.find_one({"_id": ObjectId(id_medicamento)})
        except:
            return None

    def crear(self, datos):
        obligatorios = ["codMedicamento", "nombre", "presentacion", "fechaVencimiento", "existencias"]
        faltantes = [campo for campo in obligatorios if campo not in datos]

        if faltantes:
            raise ValueError(f"Faltan los siguientes campos: {', '.join(faltantes)}")

        try:
            if isinstance(datos["fechaVencimiento"], str):
                datos["fechaVencimiento"] = datetime.strptime(datos["fechaVencimiento"], "%Y-%m-%d")
        except ValueError:
            raise ValueError("El formato de fechaVencimiento debe ser 'YYYY-MM-DD'")

        try:
            datos["existencias"] = int(datos["existencias"])
        except:
            raise ValueError("El campo 'existencias' debe ser un número entero")

        resultado = self.collection.insert_one(datos)
        return resultado.inserted_id

    def buscar_por_nombre(self, nombre):
        return list(self.collection.find({"nombre": {"$regex": nombre, "$options": "i"}}))