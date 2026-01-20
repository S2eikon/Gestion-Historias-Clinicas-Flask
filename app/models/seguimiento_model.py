from bson.objectid import ObjectId
from app.extensions import mongo
from datetime import datetime


class SeguimientoModel:
    @property
    def collection(self):
        return mongo.db.seguimientos

    def crear(self, datos):
        obligatorios = ["orden", "fecha", "estado", "observaciones"]
        faltantes = [campo for campo in obligatorios if campo not in datos]

        if faltantes:
            raise ValueError(f"Faltan los siguientes campos: {', '.join(faltantes)}")

        
        if isinstance(datos.get("fecha"), str):
            try:
                datos["fecha"] = datetime.strptime(datos["fecha"], "%Y-%m-%d")
            except Exception:
                raise ValueError("Formato de fecha inválido. Usa 'YYYY-MM-DD'.")

        resultado = self.collection.insert_one(datos)
        return str(resultado.inserted_id)

    def buscar_por_id(self, seg_id):
        if not seg_id:
            return None
        return self.collection.find_one({"_id": ObjectId(seg_id)})

    def listar_todos(self):
        return list(self.collection.find())

    def buscar_por_campo(self, filtro):
        return list(self.collection.find(filtro))
