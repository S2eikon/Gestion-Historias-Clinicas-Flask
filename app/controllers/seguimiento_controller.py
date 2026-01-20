from flask import jsonify, request
from app.services.seguimiento_service import SeguimientoService


class SeguimientoController:
    def __init__(self):
        self.service = SeguimientoService()

    def listar(self):
        estado = request.args.get("estado")
        orden = request.args.get("orden")
        seguimientos = self.service.listar(estado, orden)
        return jsonify(seguimientos), 200

    def buscar_por_id(self, id):
        seguimiento = self.service.buscar_por_id(id)
        if seguimiento:
            return jsonify(seguimiento), 200
        return jsonify({"error": "Seguimiento no encontrado"}), 404

    def crear(self):
        try:
            datos = request.get_json()
            nuevo = self.service.crear(datos)
            return jsonify({
                "mensaje": "Seguimiento creado correctamente",
                "id": nuevo
            }), 201
        except ValueError as e:
            return jsonify({"error": str(e)}), 400
        except Exception as e:
            return jsonify({"error": f"Error inesperado: {str(e)}"}), 500
