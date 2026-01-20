from flask import jsonify, request
from app.services.proveedor_service import ProveedorService


class ProveedorController:
    def __init__(self):
        self.service = ProveedorService()

    def listar(self):
        nombre = request.args.get("nombre")
        proveedores = self.service.listar(nombre)
        return jsonify(proveedores), 200

    def buscar_por_id(self, id):
        proveedor = self.service.buscar_por_id(id)
        if proveedor:
            return jsonify(proveedor), 200
        return jsonify({"error": "Proveedor no encontrado"}), 404

    def crear(self):
        try:
            datos = request.get_json()
            nuevo_id = self.service.crear(datos)
            return jsonify({
                "mensaje": "Proveedor creado correctamente",
                "id": nuevo_id
            }),   201
        except ValueError as e: 
            return jsonify({"error": str(e)}), 400
        except Exception as e:
            return jsonify({"error": f"Error inesperado: {str(e)}"}), 500
