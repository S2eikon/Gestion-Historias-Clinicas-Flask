from flask import jsonify, request
from app.services.medicamento_service import MedicamentoService

class MedicamentoController:
    def __init__(self):
        self.service = MedicamentoService()

    def listar_medicamentos(self):
        medicamentos = self.service.listar_medicamentos()
        return jsonify(medicamentos), 200

    def obtener_medicamento(self, id_medicamento):
        medicamento = self.service.obtener_medicamento(id_medicamento)
        if not medicamento:
            return jsonify({"error": "Medicamento no encontrado"}), 404
        return jsonify(medicamento), 200

    def buscar_por_nombre(self, nombre):
        medicamentos = self.service.buscar_por_nombre(nombre)
        if not medicamentos:
            return jsonify({"mensaje": f"No se encontraron medicamentos con nombre '{nombre}'"}), 404
        return jsonify(medicamentos), 200

    def crear_medicamento(self):
        try:
            datos = request.get_json()
            resultado = self.service.crear_medicamento(datos)
            if "error" in resultado:
                return jsonify(resultado), 400
            return jsonify(resultado), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 500