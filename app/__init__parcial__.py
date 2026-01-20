from flask import Flask
from app.config import Config
from app.extensions import mongo
from app.routes.curso_route import curso_bp

def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    mongo.init_app(app)

    app.register_blueprint(curso_bp, url_prefix="/cursos")
    
    return app

