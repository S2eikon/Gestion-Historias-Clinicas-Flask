from flask import Flask
from app.config import Config
from app.extensions import mongo
from app.routes.medicamento_route import medicamento_bp
from app.routes.stock_route import stock_bp
from app.routes.tratamiento_route import tratamiento_bp
from app.routes.proveedor_route import proveedor_bp
from app.routes.orden_route import orden_bp
from app.routes.seguimiento_route import seguimiento_bp
from app.routes.curso_route import curso_bp

def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    mongo.init_app(app)

    app.register_blueprint(medicamento_bp, url_prefix="/medicamentos")
    app.register_blueprint(stock_bp, url_prefix="/stock")
    app.register_blueprint(tratamiento_bp, url_prefix="/tratamientos")
    app.register_blueprint(proveedor_bp, url_prefix="/proveedores")
    app.register_blueprint(orden_bp, url_prefix="/ordenes")
    app.register_blueprint(seguimiento_bp, url_prefix="/seguimientos")
    app.register_blueprint(curso_bp, url_prefix="/cursos")
    
    return app