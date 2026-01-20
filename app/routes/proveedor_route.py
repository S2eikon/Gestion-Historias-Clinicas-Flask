from flask import Blueprint
from app.controllers.proveedor_controller import ProveedorController

proveedor_bp = Blueprint("proveedor_bp", __name__)
controller = ProveedorController()

@proveedor_bp.route("/Route", methods=["GET"])
def listar_proveedores():
    return controller.listar()

@proveedor_bp.route("/Route/<id>", methods=["GET"])
def buscar_proveedor(id):
    return controller.buscar_por_id(id)

@proveedor_bp.route("/Route", methods=["POST"])
def crear_proveedor():
    return controller.crear()