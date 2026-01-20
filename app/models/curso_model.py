from bson.objectid import ObjectId
from app.extensions import mongo

class CursoModel:
    @property
    def collection(self):
        return mongo.db.cursos

    def listar_todos(self):
        return list(self.collection.find())

    def buscar_por_id(self, id_curso):
        try:
            return self.collection.find_one({"_id": ObjectId(id_curso)})
        except:
            return None

    def crear(self, datos):
        obligatorios = ["codigo", "nombre", "duracion_horas", "nivel", "docente"]
        faltantes = [campo for campo in obligatorios if campo not in datos]

        if faltantes:
            raise ValueError(f"Faltan los siguientes campos: {', '.join(faltantes)}")

        # Validar que docente sea un objeto con nombre y correo
        if not isinstance(datos["docente"], dict):
            raise ValueError("El campo 'docente' debe ser un objeto")
        
        if "nombre" not in datos["docente"] or "correo" not in datos["docente"]:
            raise ValueError("El objeto 'docente' debe contener 'nombre' y 'correo'")

        # Validar nivel
        if datos["nivel"] not in [1, 2, 3]:
            raise ValueError("El campo 'nivel' debe ser 1 (básico), 2 (intermedio) o 3 (avanzado)")

        # Validar duracion_horas
        try:
            datos["duracion_horas"] = int(datos["duracion_horas"])
        except:
            raise ValueError("El campo 'duracion_horas' debe ser un número entero")

        resultado = self.collection.insert_one(datos)
        return resultado.inserted_id

