from flask import Blueprint
from app.controllers.curso_controller import CursoController

curso_bp = Blueprint("curso", __name__)
controller = CursoController()

@curso_bp.route("", methods=["GET"])
def listar_cursos():
    return controller.listar_cursos()

@curso_bp.route("", methods=["POST"])
def crear_curso():
    return controller.crear_curso()

