from flask import jsonify, request
from app.services.orden_service import OrdenService


class OrdenController:
    def __init__(self):
        self.service = OrdenService()

    def listar(self):
        codOrden = request.args.get("codOrden")
        proveedor = request.args.get("proveedor")
        ordenes = self.service.listar(codOrden, proveedor)
        return jsonify(ordenes), 200

    def buscar_por_id(self, id):
        orden = self.service.buscar_por_id(id)
        if orden:
            return jsonify(orden), 200
        return jsonify({"error": "Orden no encontrada"}), 404

    def crear(self):
        try:
            datos = request.get_json()
            nuevo = self.service.crear(datos)
            return jsonify({
                "mensaje": "Orden creada correctamente",
                "id": nuevo
            }), 201
        except ValueError as e:
            return jsonify({"error": str(e)}), 400
        except Exception as e:
            return jsonify({"error": f"Error inesperado: {str(e)}"}), 500
