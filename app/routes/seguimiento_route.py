from flask import Blueprint
from app.controllers.seguimiento_controller import SeguimientoController


seguimiento_bp = Blueprint("seguimiento_bp", __name__)
controller = SeguimientoController()


@seguimiento_bp.route("/Route", methods=["GET"])
def listar_seguimientos():
    return controller.listar()


@seguimiento_bp.route("/Route/<id>", methods=["GET"])
def buscar_seguimiento(id):
    return controller.buscar_por_id(id)


@seguimiento_bp.route("/Route", methods=["POST"])
def crear_seguimiento():
    return controller.crear()
