from app.models.medicamento_model import MedicamentoModel

class MedicamentoService:
    def __init__(self):
        self.model = MedicamentoModel()

    def listar_medicamentos(self):
        medicamentos = self.model.listar_todos()
        lista_final = []
        for m in medicamentos:
            m["_id"] = str(m["_id"])
            lista_final.append(m)
        return lista_final

    def obtener_medicamento(self, id_medicamento):
        medicamento = self.model.buscar_por_id(id_medicamento)
        if not medicamento:
            return None
        medicamento["_id"] = str(medicamento["_id"])
        return medicamento

    def buscar_por_nombre(self, nombre):
        medicamentos = self.model.buscar_por_nombre(nombre)
        lista = []
        for m in medicamentos:
            m["_id"] = str(m["_id"])
            lista.append(m)
        return lista

    def crear_medicamento(self, datos):
        try:
            nuevo_id = self.model.crear(datos)
            return {
                "mensaje": "Medicamento creado exitosamente",
                "id": str(nuevo_id)
            }
        except ValueError as e:
            return {"error": str(e)}
        except Exception as e:
            return {"error": f"Error al crear medicamento: {str(e)}"}