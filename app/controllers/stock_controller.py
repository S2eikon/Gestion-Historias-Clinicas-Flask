from flask import jsonify, request
from app.services.stock_service import StockService

class StockController:
    def __init__(self):
        self.service = StockService()

    def listar(self):
        nombre = request.args.get("nombre")
        datos = self.service.listar(nombre)
        return jsonify(datos)

    def buscar_por_id(self, id):
        resultado = self.service.buscar_por_id(id)
        if resultado:
            return jsonify(resultado)
        return jsonify({"error": "Stock no encontrado"}), 404

    def crear(self):
        datos = request.get_json()
        try:
            nuevo = self.service.crear(datos)
            return jsonify({"mensaje": "Stock creado correctamente", "id": str(nuevo)}), 201
        except ValueError as e:
            return jsonify({"error": str(e)}), 400