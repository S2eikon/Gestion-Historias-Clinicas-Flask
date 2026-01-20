from flask import Blueprint
from app.controllers.orden_controller import OrdenController


orden_bp = Blueprint("orden_bp", __name__)
controller = OrdenController()


@orden_bp.route("/Route", methods=["GET"])
def listar_ordenes():
    return controller.listar()


@orden_bp.route("/Route/<id>", methods=["GET"])
def buscar_orden(id):
    return controller.buscar_por_id(id)


@orden_bp.route("/Route", methods=["POST"])
def crear_orden():
    return controller.crear()
