from flask import jsonify, request
from app.services.curso_service import CursoService

class CursoController:
    def __init__(self):
        self.service = CursoService()

    def listar_cursos(self):
        cursos = self.service.listar_cursos()
        return jsonify(cursos), 200

    def obtener_curso(self, id_curso):
        curso = self.service.obtener_curso(id_curso)
        if not curso:
            return jsonify({"error": "Curso no encontrado"}), 404
        return jsonify(curso), 200

    def crear_curso(self):
        try:
            datos = request.get_json()
            resultado = self.service.crear_curso(datos)
            if "error" in resultado:
                return jsonify(resultado), 400
            return jsonify(resultado), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 500

