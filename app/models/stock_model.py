from bson.objectid import ObjectId
from datetime import datetime
from app.extensions import mongo

class StockModel:
    @property
    def collection(self):
        return mongo.db.stock

    def crear(self, datos):
        obligatorios = ["codMedicamento", "nombre", "presentacion", "fechaVencimiento", "existencias"]
        faltantes = [] 
        for campo in obligatorios:
            if campo not in datos: 
                faltantes.append(campo) 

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

        return self.collection.insert_one(datos).inserted_id

    def buscar_por_id(self, stock_id):
        if not stock_id:
            return None
        return self.collection.find_one({"_id": ObjectId(stock_id)})

    def listar_todos(self):
        return list(self.collection.find())

    def actualizar(self, stock_id, cambios):
        if not cambios:
            return None
        return self.collection.update_one({"_id": ObjectId(stock_id)}, {"$set": cambios})

    def eliminar(self, stock_id):
        return self.collection.delete_one({"_id": ObjectId(stock_id)})
