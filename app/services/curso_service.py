from app.models.curso_model import CursoModel

class CursoService:
    def __init__(self):
        self.model = CursoModel()

    def listar_cursos(self):
        cursos = self.model.listar_todos()
        lista_final = []
        for c in cursos:
            c["_id"] = str(c["_id"])
            lista_final.append(c)
        return lista_final

    def obtener_curso(self, id_curso):
        curso = self.model.buscar_por_id(id_curso)
        if not curso:
            return None
        curso["_id"] = str(curso["_id"])
        return curso

    def crear_curso(self, datos):
        try:
            nuevo_id = self.model.crear(datos)
            return {
                "mensaje": "Curso creado exitosamente",
                "id": str(nuevo_id)
            }
        except ValueError as e:
            return {"error": str(e)}
        except Exception as e:
            return {"error": f"Error al crear curso: {str(e)}"}

