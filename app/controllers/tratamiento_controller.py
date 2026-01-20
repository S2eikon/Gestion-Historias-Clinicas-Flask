from flask import jsonify, request
from app.services.tratamiento_service import TratamientoService


class TratamientoController:
    def __init__(self):
        self.service = TratamientoService()

    def listar(self):
        nombre = request.args.get("nombre")
        tratamientos = self.service.listar(nombre)
        return jsonify(tratamientos), 200

    def buscar_por_id(self, id):
        tratamiento = self.service.buscar_por_id(id)
        if tratamiento:
            return jsonify(tratamiento), 200
        return jsonify({"error": "Tratamiento no encontrado"}), 404

    def crear(self):
        try:
            datos = request.get_json()
            nuevo = self.service.crear(datos)
            return jsonify({
                "mensaje": "Tratamiento creado correctamente",
                "id": str(nuevo)
            }), 201
        except ValueError as e:
            return jsonify({"error": str(e)}), 400
        except Exception as e:
            return jsonify({"error": f"Error inesperado: {str(e)}"}), 500
