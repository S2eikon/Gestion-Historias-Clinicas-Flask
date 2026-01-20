from flask import Blueprint
from app.controllers.stock_controller import StockController

stock_bp = Blueprint("stock_bp", __name__)
controller = StockController()

@stock_bp.route("/Route", methods=["GET"])
def listar_stock():
    return controller.listar()

@stock_bp.route("/Route/<id>", methods=["GET"])
def buscar_stock(id):
    return controller.buscar_por_id(id)

@stock_bp.route("/Route", methods=["POST"])
def crear_stock():
    return controller.crear()