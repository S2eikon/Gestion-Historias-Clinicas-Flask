from bson.objectid import ObjectId
from app.extensions import mongo


class ProveedorModel:
    @property
    def collection(self):
        return mongo.db.proveedores

    def crear(self, datos):
        
        if "correo" in datos and "email" not in datos:
            datos["email"] = datos["correo"]

        obligatorios = ["codProveedor", "nombre", "direccion", "ciudad", "telefono", "email"]
        faltantes = [campo for campo in obligatorios if campo not in datos]

        if faltantes:
            raise ValueError(f"Faltan los siguientes campos: {', '.join(faltantes)}")

        resultado = self.collection.insert_one(datos)
        return str(resultado.inserted_id)

    def buscar_por_id(self, prov_id):
        if not prov_id:
            return None
        return self.collection.find_one({"_id": ObjectId(prov_id)})

    def listar_todos(self):
        return list(self.collection.find())

    def actualizar(self, prov_id, cambios):
        if not cambios:
            return None
        return self.collection.update_one({"_id": ObjectId(prov_id)}, {"$set": cambios})

    def eliminar(self, prov_id):
        return self.collection.delete_one({"_id": ObjectId(prov_id)})
