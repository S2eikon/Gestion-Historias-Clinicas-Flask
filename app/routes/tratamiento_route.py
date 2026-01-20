from flask import Blueprint
from app.controllers.tratamiento_controller import TratamientoController


tratamiento_bp = Blueprint("tratamiento_bp", __name__)
controller = TratamientoController()


@tratamiento_bp.route("/Route", methods=["GET"])
def listar_tratamientos():
    return controller.listar()


@tratamiento_bp.route("/Route/<id>", methods=["GET"])
def buscar_tratamiento(id):
    return controller.buscar_por_id(id)


@tratamiento_bp.route("/Route", methods=["POST"])
def crear_tratamiento():
    return controller.crear()
