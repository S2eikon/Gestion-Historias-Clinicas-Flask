from flask import Blueprint, request
from app.controllers.medicamento_controller import MedicamentoController

medicamento_bp = Blueprint("medicamento", __name__)
controller = MedicamentoController()

@medicamento_bp.route("/Route", methods=["GET"])
def listar_medicamentos():
    nombre = request.args.get("nombre")
    if nombre:
        return controller.buscar_por_nombre(nombre)
    return controller.listar_medicamentos()

@medicamento_bp.route("/Route/<id_medicamento>", methods=["GET"])
def obtener_medicamento(id_medicamento):
    return controller.obtener_medicamento(id_medicamento)

@medicamento_bp.route("/Route", methods=["POST"])
def crear_medicamento():
    return controller.crear_medicamento()